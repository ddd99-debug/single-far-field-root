# Complete proof of the exact C089 selected statement A–E

This proof reproduces all carrying geometry, outgoing/reciprocity/shape foundations, full physical source error transfer, exact numerical input arrays, complete executable integer arithmetic, tail arguments, and actual arithmetic outputs. No prior verifier verdict is a premise. Original k,d and unit incidence are fixed. Formal status is NOT_FORMALIZED. This is not a full proof of original obstacle uniqueness or an exact counterpair.

## Scope and module correspondence

A is the six-step retained path and its whole-response/geometry certificate; B is the exact retained endpoint4-to5 derivative/common response and actual finite remainder; C is the all-real-wall cost certificate ONLY at endpoint0; D is the analytic norm obstruction for arbitrary actual smooth obstacles; E is the separate width3.2 pair spectral exclusion. No transfer of an old-background derivative to a new wall or of a baseline witness to another endpoint is made. The later finite-family compactness, uniform-remainder attempt, nonzonal diagnostic and width4 spectral-test failure are outside this submitted statement.

The module files below are reproduced verbatim. Historical labels AUTHOR_RESEARCH or pending review inside them describe their writing state, not a premise or a claimed fresh verdict. The final exact statement supplied with this proof determines the selected scope. Intermediate failed enclosures retained inside a module are not used as positive evidence; the repaired final arithmetic is identified there. Local case numbering and normalization are specified in each module.


# MODULE A — COMPLETE CARRYING TEXT

# Complete retained finite-chain proof

The earlier frozen five-endpoint statement/proof is preserved byte-for-byte. Its full carrying proof, data, programs and actual outputs are included next; no verdict is a dependency.

# Complete standalone proof packet

RH_MODE=RETHLAS_ONLY; AUTHOR_PROOF pending independent review. This packet certifies only the explicitly scoped theorem at its end. Original full-class problem UNRESOLVED.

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







## Arbitrary smooth boundary data lifting

The preceding homogeneous-inner-trace form also solves any smooth whole Dirichlet data g: choose a smooth lift supported in a collar of the inner wall, subtract it, and solve the resulting bounded volume functional in the zero-trace space using the already proved inverse. The lift is zero near the surrounding sphere, so its exterior completion is outgoing and the full outgoing boundary relation is unchanged. This proves the precise smooth outgoing Dirichlet existence used for U−V. No interior eigenvalue exclusion is imposed.

# Exact special-function and interval facts used by the computation

Define h_n(z) by

h_n(z)=e^(iz)sum_(m=0)^n i^(m−n−1)(n+m)!/[2^m m!(n−m)! z^(m+1)].

Direct substitution gives z²h_n''+2zh_n'+(z²−n(n+1))h_n=0 and outgoing leading coefficient(−i)^(n+1). Its regular real part at positive z is

j_n(z)=z^n/(2n+1)!! sum_(s>=0) (−1)^s z^(2s)/[2^s s! product_(r=1)^s(2n+2r+1)],

obtained by the Frobenius recurrence and fixed at n=0 by sin(z)/z. Its imaginary part starts y_0=−cos(z)/z, y_1=−cos(z)/z²−sin(z)/z and obeys the three-term recurrence. The real/imaginary Wronskian is1/z², so h_n(6) never vanishes.

For an explicit reciprocal bound, set v=zh_n and S=v conjugate(v) at real z. The ODE gives S'''+4(1−n(n+1)/z²)S'+4n(n+1)S/z³=0. Inserting the finite polynomial S=sum c_m z^(−2m), c0=1, gives

c_(m+1)=(2m+1)[n(n+1)−m(m+1)]c_m/[2(m+1)].

All coefficients through m=n are positive and c_n=((2n−1)!!)^2. Hence |1/h_n(6)|<=min(6,6^(n+1)/(2n−1)!!). This is a derived identity, not an unchecked imported special-function estimate. The finite formula and recurrence also give the analytic majorant used for every complex Taylor remainder in the whole-wall certificate.

The source code represents a real interval by integer endpoints divided by2^256. Addition and subtraction are exact integer operations, products use floor/ceiling division by2^256, quotients enclose all four endpoint quotients (and reject intervals containing zero), and square roots use integer isqrt rounded outward. Complex intervals are pairs of real intervals. Thus every real endpoint of every interval encloses its exact arithmetic value; no binary64 result is used in an inequality.

Every selected decimal coefficient is converted through Fraction(str(value)), giving its exact written decimal rational. The regular j_n(6) series is summed through index100 and enlarged by the next alternating term; from that index onward the positive term ratios decrease and are less than1. Exponentials are Taylor summed with the explicit full bound3^ceil(|q|)|q|^(T+1)/(T+1)!, or the uniform3^10 10^121/121! bound at real centers |q|<10. Machin's identity pi=16 arctan(1/5)−4 arctan(1/239) is evaluated with alternating-series remainder. These explain every transcendental enclosure in the supplied programs.

Legendre polynomials are generated by P0=1,P1=mu,(n+1)P_(n+1)=(2n+1)mu P_n−n P_(n−1). Their generating-function integral gives |P_n|<=1 on[-1,1]. For the complex tube of radius1/64 around this interval, the sum of distances to±1 is at most2+2/64<5/4+4/5, so it lies inside the Bernstein ellipse with parameter5/4. On that ellipse, write z=(w+w^−1)/2. The polynomial w^n P_n((w+w^−1)/2) has degree2n and is bounded by1 on |w|=1; the maximum principle applied to its reciprocal polynomial gives |P_n(z)|<=(5/4)^n. This justifies the whole complex tube bound without sampling it.

The Taylor-jet product, reciprocal, exponential and radial/Legendre recurrences in the whole-wall code are formal power-series identities. The first21 coefficients at a rational cell center are enclosed outward. The complementary Cauchy tail bounds are included explicitly. The exact angular moment code integrates each polynomial monomial exactly on[-1,1]; for oscillatory moments it adds the entire exponential remainder. Accordingly no meridional or angular quadrature is a premise of the final certificate.

# Explicit admissibility, protected path and physical scaling

All normalized coordinates use the same fixed target k through y=k O^T x, Oe3=d. If U(y)=exp(iy3)+s(y), then U_phys(x)=U(k O^T x) has the SAME coefficient-one incidence exp(ikx·d), Helmholtz wavenumber k, outgoing scattered field, and f_phys(hat x)=f_y(O^T hat x)/k. This proves the scale/rotation return rather than changing the original frequency.

The polynomial B_j^8(t)=binom(8,j)t^j(1−t)^(8−j) is nonnegative on[0,1] and sums to1. For each beta in[-1/5,9/5]^9, the radius r(mu)=6+sum beta_j B_j^8((mu+1)/2) lies in[29/5,39/5]. Differentiation of the Bernstein basis gives |r_mu|<=8 and |r_mumu|<=56; a unit-speed great circle therefore has |r'|<=8 and |r''|<=64. The positive analytic radial surface X=c+r omega bounds a complete embedded one-sided analytic solid about c. Every point outside it can escape radially from c, so its exterior is connected.

For radial access from the COMMON origin, its outward normal is (r omega−grad_S r)/sqrt(r²+|grad_S r|²). With c=±2e3,

X·nu=[r²+r c·omega−c·grad_S r]/sqrt(r²+|grad_S r|²)>0,

because the numerator is at least(29/5)(19/5)−16=151/25. The origin lies inside both obstacles. Every ray can only cross a boundary outwards, hence exits each solid once; this gives common and individual radial access. Each obstacle contains open B_(19/5)(0), their closures lie inside B10, and their union contains open B_sqrt(741/25)(0): for any ray choose the center with nonnegative projection, so its squared distance from that chosen center is strictly less than741/25+4=(29/5)². The strictly smaller closed B5 is contained in the union's interior, and closed B_(7/2) is contained in each individual interior.

The fixed closed balls P±=closed B_(1/4)(±(15/2)e3) remain strictly in their own solids with clearance at least1/20: their closed1/20 neighborhoods are within radius29/5 of their own centers. They stay at distance at least29/20 from the opposite closure, since the minimum distance from a point in P± to the opposite center is37/4 and the maximal opposite radius is39/5. Their centers themselves are at distance at least17/10 from the opposite closure and belong to their own solid; thus d_H(closure D+,closure D−)>=17/10. Both obstacles are mutually noncontained. All these lengths divide by k physically.

The optional nonzonal extension and its reach proof are reproduced separately below. For the active zonal box, along a unit-speed great circle |X''|<=64+16+39/5<88. A radial chord obeys |X(omega)−X(eta)|>=2(29/5)sin(s/2)>=2(29/5)s/pi, where s is their spherical distance. Since the initial tangent is normal-orthogonal, |nu_X·(X(eta)−X(omega))|<44s². Thus chord² divided by twice the absolute normal chord is greater than4(29/5)²/(88pi²)>3/20. Two nearest points to a point at distance less than3/20 would contradict this bound after subtracting their equal-distance equations. Hence every boundary has reach>3/20, independently of the selected endpoint coefficients.

Every coefficient segment joining two frozen endpoints remains in the convex box. Its material velocity is eta(omega)omega, eta=sum_j (beta_new,j−beta_old,j) B_j^8, whose absolute value is at most max_j|beta_new,j−beta_old,j|. Summing these exact bounds proves the asserted finite path cost. The endpoint coefficient decimals are exact rationals; every eta in a proof is the exact difference of its endpoint rationals, not a separately rounded diagnostic optimizer number.

These box and path restrictions define a construction subclass. They are not added hypotheses on, or a reduction of, the original all-obstacle question. The retained updates have genuinely varying Bernstein coefficients and are not rigid translations. All complete fields include the whole original walls, including the interacting portions that are inaccessible from the opposite obstacle; no opposite-wall evaluation is made.

# Addendum to the unchanged frozen family: explicit reach

This supplements GEOMETRY.md without changing its geometry or bounds. AUTHOR_PROOF, pending independent review.

For a unit-speed great circle omega(s), put F_l(s)=omega1(s)P_l(omega3(s)). Since each coordinate has derivative of modulus at most1 and second derivative -omega_i,

|F_l''| <= 1+3l(l+1)/2+(l-1)l(l+1)(l+2)/8.

For l=0,1,2,3 these bounds are1,4,13,34. Dividing by the budget weights1,2,4,7 gives ratios at most34/7<5. Therefore the nonzonal addition allowed by sum_l(1+l(l+1)/2)|zeta_l|<=1/100 has great-circle second derivative at most1/20. The Bernstein part has second derivative at most64. Consequently every member of the full frozen family satisfies

r>=579/100, |r'|<=801/100, |r''|<=1281/20.

For X(s)=c+r(s)omega(s),

|X''| <= |r''|+2|r'|+r <=64.05+16.02+7.81=87.88<88.

For two spherical parameters separated by shortest great-circle length s<=pi, positivity of the radii gives

|X(omega)-X(eta)|>=2r_min sin(s/2)>=2r_min s/pi.

The initial tangent vector is perpendicular to the surface unit normal nu at X(omega). Integrating X'' twice therefore gives

|nu dot (X(eta)-X(omega))|<44s².

Thus the ratio |X(eta)-X(omega)|² / (2|nu dot (X(eta)-X(omega))|) is greater than4r_min²/(88pi²)>4(579/100)²/880>3/20, using pi²<10. If a point at distance less than3/20 from the surface had two nearest points x,y, first-order stationarity gives z-x parallel to nu_x and equal-distance subtraction gives |x-y|²=2(z-x) dot(y-x), contradicting that ratio. The compact embedded surface always has a nearest point, hence its reach is greater than3/20 (at least a slightly larger explicit constant).

This proves the same uniform reach margin for the full nonzonal extension, not just its active zonal slice. All physical distances divide by fixed k. No PDE or residual conclusion follows from reach alone.

# Continuous full-response endpoint certificate

## Scope

This is the method and exact dependency boundary, not an assertion that pending computations have finished. It applies to the active zonal beta box of GEOMETRY.md. The two fields always solve separate COMPLETE exterior problems for the same original unit plane. No trace on the opposite wall is used.

## Fixed-domain direct theorem used

Let D be a bounded smooth obstacle with connected exterior and let k>0. Given smooth whole Dirichlet data g, there is exactly one outgoing solution e of (Delta+k²)e=0 on the entire exterior with trace g. It is smooth up to the boundary and has a far-field expansion with every fixed angular derivative. At our normalized k=1, the outgoing multipliers h_l'(R)/h_l(R) on a surrounding sphere have strictly positive imaginary part, hence the homogeneous exterior problem is injective; a compact perturbation of the coercive zero-frequency form gives surjectivity. The full derivation, spherical nonvanishing argument, regularity and outgoing expansion have been read in phase074/SUBMITTED_PROOF_REQ2.md Appendix F (lines253–294). This precise fixed-domain theorem supplies no uniform inverse for arbitrary moving shapes.

## Uniform explicit stability on this box

In coordinates centered at its OWN center, r∈[29/5,39/5] and |grad_S r|<=8. Therefore |x|<8, x·nu>29/10, and boundary area A<512pi. Applying the exact multiplier

Q=2Re[(x·grad(conj e)+conj e+i|x|conj e)grad e]-x(|grad e|²-|e|²)

gives div Q=|e_r-ie|²+|grad_tan^r e|²>=0. The outer outgoing flux tends to0. On the inner wall, expanding Q·nu and using Cauchy–Schwarz yields

||partial_nu e||₂ <= C1 ||grad_Gamma g||₂+C0||g||₂,
C1=2R/a0+sqrt(R/a0)<8, C0=2(1+R)/a0<7.

The FULL signed Green formula is e=integral(g partial_nu Phi-Phi partial_nu e), Phi=e^(i|x-y|)/(4pi|x-y|). Both terms contribute to the far-field bound. For the FF1 convention e~e^(ir)FF1/r,

||FF1_e||₂<=sqrt(A/(4pi))[8||grad_Gamma g||₂+8||g||₂].

If b>=sup_Gamma|g| and b1>=sup_mu|d_mu(g composed with wall)|, then ||g||₂<=sqrt(A)b and ||grad_Gamma g||₂<=sqrt(A)b1/(29/5). Thus

||FF1_e||₂<512[(40/29)b1+8b],
||f_e||₂<2048pi[(40/29)b1+8b] <(45056/7)[(40/29)b1+8b].

The same signed representation gives a pointwise error bound smaller than this L² majorant because its pointwise factor is1/sqrt(4pi) times the displayed L² bound. In particular forward-point errors are not inferred from arbitrary L²-smallness.

This is a continuous PDE inverse estimate; no finite QR conditioning or sampling density is used. Its complete elementary proof is in Appendix F0 of the same source (lines181–252), reread for this task.

## Whole wall and outgoing trial

At each frozen endpoint the local total trial is V=e^(ir mu)+sum_(n=0)^72 c_n h_n(r)/h_n(6)P_n(mu), times the incident center phase e^(±2i). Every c_n is its written decimal rational. All singularities are at its OWN center inside the obstacle. Therefore U−V is outgoing on the whole actual exterior with whole trace −V, and the preceding estimate applies directly. The omitted physical response is bounded by this defect; no asserted tail of an unknown fitted density is needed.

`whole_trace_certificate.py CASE` encloses V composed with the entire meridian, including both poles, by order20 Taylor jets at512 exact rational cell midpoints, with exact dyadic outward arithmetic. For the complex tube distance1/64 around[-1,1], the box implies |r|>28/5, |exp(ir)|,|exp(ir mu)|<2 and |P_n|<=(5/4)^n. Consequently the finite Hankel inverse-power formula gives

K=2+2sum_n |c_n|_1 min(6,6^(n+1)/(2n−1)!!) (5/4)^n sum_(m=0)^n (n+m)!/[2^m m!(n−m)!(28/5)^(m+1)].

With delta=1/512 and t0=delta/(1/64)=1/8, the omitted Taylor tails are K t0^21/(1−t0) for value and64K t0^20(21−20t0)/(1−t0)² for the mu derivative. Exact interval endpoints include these tails and all rounding. This argument covers the continuous wall, rather than using holdout values as a certificate.

## Entire angular norm

Write F± for the finite local FF1 polynomials. Their entire translated difference is E F+−E^−1 F−, E=exp(2i(1−mu)). Its squared norm is

2pi[integral_(−1)^1(|F+|²+|F−|²)−2Re(e^(4i)integral_(−1)^1e^(−4i mu)F+conj(F−))].

`all_angle_certificate.py` encloses polynomial integrals exactly and every exponential moment by a100-term Taylor expansion plus its full explicit remainder. Machin's arctangent identity encloses pi with alternating-series remainder. This is not angular quadrature. Multiplication by4pi gives the current f convention.

For each endpoint j, let N_j be its exact finite-trial norm interval and E_j the sum of the two whole-response error bounds above. Then the complete actual physical norm lies in (N_j.lower−E_j.upper,N_j.upper+E_j.upper)/k. Comparing successive intervals can certify finite non-diagonal decreases. It proves neither a current Jacobian nor a uniform iteration estimate; those are separate objects handled by A1 and later work.

## Reproduction and first open gate

Run the source builders and exact certificates from this directory with the installed interpreter. `CERT_INPUTS.json` contains all exact endpoint geometry and trial coefficients; hash binding is required before final submission. The first open computational gate until outputs return is that every continuous wall majorant be small enough for disjoint actual norm intervals. A large majorant would mean this certificate failed, not actual residual growth.


# Exact reproducibility data

The following JSON is the entire mathematical input fixture. Every numeric literal denotes its exact decimal rational. The source builders/optimizer are not prerequisites.

```json
[
  {
    "case": 0,
    "beta": [
      -0.03787222063511271,
      0.8769244502230195,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      0.6123484839476737,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.6397690588037537,
      1.8
    ],
    "plus_control": [
      -0.03787222063511271,
      0.8769244502230195,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2
    ],
    "minus_control": [
      -0.2,
      0.6123484839476737,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.6397690588037537,
      1.8
    ],
    "plus": {
      "coeffs": [
        [
          -0.0074953015105317,
          -0.01811034531133624
        ],
        [
          0.14268393778193872,
          0.5190168147322086
        ],
        [
          -0.34208360208998057,
          0.061572673369938366
        ],
        [
          0.045287812872003355,
          0.8109717919642947
        ],
        [
          -1.6535891532110583,
          0.1175950134059757
        ],
        [
          -0.17166086956850002,
          -1.749542619027639
        ],
        [
          1.3758724963122715,
          -0.031604891949717044
        ],
        [
          -0.19089330822595083,
          0.7872718304553757
        ],
        [
          -0.2688667577420021,
          -0.24876689636557114
        ],
        [
          0.15724312538970575,
          0.008213713337993282
        ],
        [
          -0.08759482514081032,
          0.04430420530975784
        ],
        [
          0.02817249707225434,
          -0.06686309342928878
        ],
        [
          0.01772769349487697,
          0.045980181843980526
        ],
        [
          -0.02769808310252323,
          -0.013688898976229928
        ],
        [
          0.01848716960203285,
          -0.0048779389512205095
        ],
        [
          -0.0070377508410466635,
          0.010022263845150743
        ],
        [
          -0.0005990517940425822,
          -0.008048807618556746
        ],
        [
          0.0036251579937330936,
          0.003873651846591003
        ],
        [
          -0.00340171050228574,
          -0.00046832933139059825
        ],
        [
          0.001885306120197672,
          -0.0011658013085570286
        ],
        [
          -0.0004665103924414488,
          0.0013715064520522086
        ],
        [
          -0.00032489451496529734,
          -0.0008976240650891462
        ],
        [
          0.0005301481223004412,
          0.0003318453081474244
        ],
        [
          -0.0004038579733735681,
          4.356697193435409e-05
        ],
        [
          0.0001874728234911282,
          -0.0001863636808740062
        ],
        [
          -1.980540681473743e-05,
          0.00017269767168781995
        ],
        [
          -5.9928405672477076e-05,
          -9.792377998378285e-05
        ],
        [
          7.03497841350721e-05,
          2.694678647890042e-05
        ],
        [
          -4.70005550910773e-05,
          1.4200466198159622e-05
        ],
        [
          1.8423850930220217e-05,
          -2.6287670371852604e-05
        ],
        [
          1.1263448951042327e-06,
          2.1147328931136536e-05
        ],
        [
          -9.113597898727333e-06,
          -1.0635195903246696e-05
        ],
        [
          8.997649471796887e-06,
          1.938925050278008e-06
        ],
        [
          -5.438593795764225e-06,
          2.5733010597442757e-06
        ],
        [
          1.7835574143787208e-06,
          -3.5218899355375975e-06
        ],
        [
          4.9078654762351e-07,
          2.5640615751685267e-06
        ],
        [
          -1.2858059949019454e-06,
          -1.1551680755110905e-06
        ],
        [
          1.1332270869005131e-06,
          9.750663410068318e-08
        ],
        [
          -6.295753977427722e-07,
          3.989690020579868e-07
        ],
        [
          1.6826436888194298e-07,
          -4.6068278865646316e-07
        ],
        [
          9.693324031104255e-08,
          3.1016140952734444e-07
        ],
        [
          -1.7501627329550912e-07,
          -1.2550540980408214e-07
        ],
        [
          1.4185472834014775e-07,
          -3.0073265750910063e-09
        ],
        [
          -7.306989835363449e-08,
          5.7810143945530004e-08
        ],
        [
          1.514087153203792e-08,
          -5.9560293851105716e-08
        ],
        [
          1.5902656478715404e-08,
          3.755445845944537e-08
        ],
        [
          -2.3376152338775214e-08,
          -1.3614978270625102e-08
        ],
        [
          1.7725746874063133e-08,
          -2.0276341922969914e-09
        ],
        [
          -8.506351826377167e-09,
          8.087217083377086e-09
        ],
        [
          1.2405403192452958e-09,
          -7.657210858906492e-09
        ],
        [
          2.4081278055376695e-09,
          4.557575359026693e-09
        ],
        [
          -3.0898078563765693e-09,
          -1.4701520858626586e-09
        ],
        [
          2.2157039637445155e-09,
          -4.3923059515681236e-10
        ],
        [
          -9.927958933270559e-10,
          1.1088017398367003e-09
        ],
        [
          8.085099292298207e-11,
          -9.819773202679416e-10
        ],
        [
          3.4948679936958266e-10,
          5.545513571165188e-10
        ],
        [
          -4.05939687020962e-10,
          -1.5729656405568057e-10
        ],
        [
          2.7715976380305186e-10,
          -7.641832353013262e-11
        ],
        [
          -1.1585640287155277e-10,
          1.5005207735270143e-10
        ],
        [
          1.288375155622929e-12,
          -1.2565631491885499e-10
        ],
        [
          4.9414792768828114e-11,
          6.750278361295634e-11
        ],
        [
          -5.2866069714893946e-11,
          -1.6554345175037742e-11
        ],
        [
          3.426271859784449e-11,
          -1.1939635006405232e-11
        ],
        [
          -1.3089621037218169e-11,
          1.9805045557099024e-11
        ],
        [
          -1.058444246202435e-12,
          -1.5699294659095862e-11
        ],
        [
          6.636937158386995e-12,
          8.000457669058956e-12
        ],
        [
          -6.310819915584934e-12,
          -1.749420718914734e-12
        ],
        [
          3.6185135438277775e-12,
          -1.4461339156047247e-12
        ],
        [
          -1.0858855589595292e-12,
          2.129284610412696e-12
        ],
        [
          -2.69931735712362e-13,
          -1.5599430788464053e-12
        ],
        [
          5.609941788426992e-13,
          7.739925538411728e-13
        ],
        [
          -3.4984239453978095e-13,
          -2.550929870696112e-13
        ],
        [
          1.0647920804244791e-13,
          4.359185085462999e-14
        ]
      ]
    },
    "minus": {
      "coeffs": [
        [
          0.03605967019417782,
          -0.024709077606105315
        ],
        [
          0.04856558880677555,
          0.5530897845979212
        ],
        [
          -0.22040150926742946,
          0.009071733468557384
        ],
        [
          -0.08452437555325583,
          0.9449049105902095
        ],
        [
          -1.7053552273291577,
          -0.07630856218905982
        ],
        [
          -0.022721868320658672,
          -1.7716785755381728
        ],
        [
          1.411778588587605,
          -0.013247053046054443
        ],
        [
          -0.004353679424106784,
          0.8599075314489129
        ],
        [
          -0.3130794552846511,
          0.09612392200895867
        ],
        [
          -0.15612468071306973,
          0.12921543381718892
        ],
        [
          -0.3503613885049455,
          -0.010039676146931822
        ],
        [
          -0.20685914894089283,
          -0.23598489861808453
        ],
        [
          -0.06315362298443469,
          -0.22991662455553621
        ],
        [
          0.03740335271148029,
          -0.2292189529004428
        ],
        [
          0.1452169018134747,
          -0.15088778930325605
        ],
        [
          0.16593902037233657,
          -0.04528088209921888
        ],
        [
          0.14887017778059763,
          0.03148985376352549
        ],
        [
          0.10299998637281754,
          0.09062242013044
        ],
        [
          0.041240979403383976,
          0.10985034990291824
        ],
        [
          -0.00924030472130286,
          0.09932716257255925
        ],
        [
          -0.044905294670375705,
          0.07160058268419492
        ],
        [
          -0.06034680817835571,
          0.035301554297020914
        ],
        [
          -0.057891195362768495,
          0.0029167528312869584
        ],
        [
          -0.04436523858733863,
          -0.020496039511377236
        ],
        [
          -0.02537199223514457,
          -0.03262514756766856
        ],
        [
          -0.007012115296997517,
          -0.03414041170549489
        ],
        [
          0.0070943567775534596,
          -0.028304471056884262
        ],
        [
          0.015401556601756525,
          -0.018502816609414753
        ],
        [
          0.017930866541624735,
          -0.00806220630655712
        ],
        [
          0.016061165939590998,
          0.0006611938456708975
        ],
        [
          0.011559637008295322,
          0.006474183760794766
        ],
        [
          0.006186319939972381,
          0.009118644322438193
        ],
        [
          0.001316214327214452,
          0.009102063190058903
        ],
        [
          -0.002245079673111964,
          0.007292971261405136
        ],
        [
          -0.004207664852959124,
          0.004635507988591985
        ],
        [
          -0.004704899777753879,
          0.0019381029053940732
        ],
        [
          -0.0041187755844270995,
          -0.00025501500935940196
        ],
        [
          -0.002919637143634972,
          -0.0016774866285811222
        ],
        [
          -0.0015456433909736417,
          -0.00230479323363928
        ],
        [
          -0.0003231714009821807,
          -0.0022777675852576904
        ],
        [
          0.0005591278461847845,
          -0.0018184267267571971
        ],
        [
          0.0010420437572170305,
          -0.0011599162143840478
        ],
        [
          0.0011643505538497562,
          -0.0004962286312129762
        ],
        [
          0.0010220364917947293,
          4.244847750273371e-05
        ],
        [
          0.0007306018751778513,
          0.0003937372929104374
        ],
        [
          0.00039585516027907487,
          0.0005525261803788291
        ],
        [
          9.660450534983525e-05,
          0.0005525930229562159
        ],
        [
          -0.00012153148758362105,
          0.0004470128760110894
        ],
        [
          -0.00024382219178784525,
          0.00029136856932446834
        ],
        [
          -0.0002788432042614989,
          0.0001321674445915658
        ],
        [
          -0.00024897056054611663,
          9.50112533848274e-07
        ],
        [
          -0.00018140804207378595,
          -8.673490392257598e-05
        ],
        [
          -0.00010131555537814518,
          -0.00012890942159335687
        ],
        [
          -2.7670278461225152e-05,
          -0.00013295137002586978
        ],
        [
          2.827159883541894e-05,
          -0.00011100148270808142
        ],
        [
          6.248372456493225e-05,
          -7.600296191570751e-05
        ],
        [
          7.643355521941728e-05,
          -3.892921335052377e-05
        ],
        [
          7.48633639044851e-05,
          -7.334110830159568e-06
        ],
        [
          6.369148686778228e-05,
          1.493445400343111e-05
        ],
        [
          4.841670521446881e-05,
          2.7190571603993466e-05
        ],
        [
          3.31796859795863e-05,
          3.092134729787571e-05
        ],
        [
          2.0450551769887456e-05,
          2.8700830101910498e-05
        ],
        [
          1.1188936480233704e-05,
          2.326353049777346e-05
        ],
        [
          5.27053590843679e-06,
          1.6878874211304204e-05
        ],
        [
          1.983854056544973e-06,
          1.1058593392024465e-05
        ],
        [
          4.525752448014979e-07,
          6.544939770848739e-06
        ],
        [
          -8.982978358675972e-08,
          3.479408460309725e-06
        ],
        [
          -1.8065204503335597e-07,
          1.6424504131192266e-06
        ],
        [
          -1.2591438538026403e-07,
          6.755378759643741e-07
        ],
        [
          -6.041412434152815e-08,
          2.3483605421540404e-07
        ],
        [
          -2.126755311209893e-08,
          6.553151752376792e-08
        ],
        [
          -5.192057014382896e-09,
          1.3290886810982368e-08
        ],
        [
          -6.875682633347085e-10,
          1.502292190709838e-09
        ]
      ]
    }
  },
  {
    "case": 1,
    "beta": [
      -0.08988175332977397,
      1.2883089412752744,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      0.6041324670397217,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.1397690588037537,
      1.8
    ],
    "plus_control": [
      -0.08988175332977397,
      1.2883089412752744,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2
    ],
    "minus_control": [
      -0.2,
      0.6041324670397217,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.1397690588037537,
      1.8
    ],
    "plus": {
      "coeffs": [
        [
          -0.031351709275060445,
          -0.02206145502656193
        ],
        [
          0.20512307240437713,
          0.5195669608319663
        ],
        [
          -0.41175287370577196,
          0.08910698947247743
        ],
        [
          0.06926127631475164,
          0.7456376284039058
        ],
        [
          -1.586906147512841,
          0.1847778087011894
        ],
        [
          -0.3137676999825574,
          -1.7488048825994826
        ],
        [
          1.5057665242195415,
          -0.13338065805966837
        ],
        [
          -0.22407274821286036,
          0.9343873607654838
        ],
        [
          -0.33146400797999404,
          -0.34991584360343675
        ],
        [
          0.24925003852609118,
          0.022479050836226408
        ],
        [
          -0.14710613215927115,
          0.09282579642614017
        ],
        [
          0.036564109580554,
          -0.128284840731554
        ],
        [
          0.04316734198510284,
          0.08521370141636532
        ],
        [
          -0.06046819049009668,
          -0.022633346732641453
        ],
        [
          0.04078968163421247,
          -0.016617335609734465
        ],
        [
          -0.013778512397551016,
          0.028099751574255295
        ],
        [
          -0.005423609509899539,
          -0.021837352101415464
        ],
        [
          0.0127545465823351,
          0.009425379351596548
        ],
        [
          -0.011005438657920716,
          0.0007811661754410874
        ],
        [
          0.00548027148461387,
          -0.005533473566430687
        ],
        [
          -0.0004231922902382719,
          0.0055855881358542895
        ],
        [
          -0.0022899866281556416,
          -0.003293174866857643
        ],
        [
          0.002712098126916798,
          0.0007844528283600685
        ],
        [
          -0.0018132523156299248,
          0.0007993471698708988
        ],
        [
          0.0006195868374744471,
          -0.0012707136795812397
        ],
        [
          0.00023547754100653929,
          0.0009918394659312701
        ],
        [
          -0.0005730720490121663,
          -0.0004494339127657397
        ],
        [
          0.0005133926295664515,
          -6.206736561602897e-06
        ],
        [
          -0.00027712761907489037,
          0.00023456722920611408
        ],
        [
          4.63008103042497e-05,
          -0.0002565078073357449
        ],
        [
          8.95222681932363e-05,
          0.00016528744446630617
        ],
        [
          -0.00012306585953300947,
          -5.314261208618609e-05
        ],
        [
          9.136896027562861e-05,
          -2.5020444927528632e-05
        ],
        [
          -3.9078236158125005e-05,
          5.4938305978830877e-05
        ],
        [
          -3.0232561684636084e-06,
          -4.8502770074861006e-05
        ],
        [
          2.3336760890910603e-05,
          2.6110135622346655e-05
        ],
        [
          -2.4553222327178318e-05,
          -4.406438263374076e-06
        ],
        [
          1.554918429360433e-05,
          -8.418703844821903e-06
        ],
        [
          -4.8544759760860975e-06,
          1.1683858127345632e-05
        ],
        [
          -2.521097473775172e-06,
          -8.787964253516113e-06
        ],
        [
          5.3189457164341555e-06,
          3.873940109113788e-06
        ],
        [
          -4.682728938935428e-06,
          1.5569203215965224e-07
        ],
        [
          2.53496600687747e-06,
          -2.1629191895818516e-06
        ],
        [
          -4.4717239596965606e-07,
          2.3530865348324263e-06
        ],
        [
          -7.993842323857714e-07,
          -1.537561607682614e-06
        ],
        [
          1.1307842340762656e-06,
          5.222745786386326e-07
        ],
        [
          -8.637332046876165e-07,
          2.0224466254015666e-07
        ],
        [
          3.9235339137038925e-07,
          -4.969682530893439e-07
        ],
        [
          1.9909005184721842e-09,
          4.5675927955438243e-07
        ],
        [
          -2.0447657818530737e-07,
          -2.5974552603925167e-07
        ],
        [
          2.3008229078793485e-07,
          5.800905700922657e-08
        ],
        [
          -1.546878205278861e-07,
          6.840009497776343e-08
        ],
        [
          5.625077536708e-08,
          -1.072950437073188e-07
        ],
        [
          1.6203679231581022e-08,
          8.608416613436174e-08
        ],
        [
          -4.739538819924232e-08,
          -4.201699857928403e-08
        ],
        [
          4.529997149683942e-08,
          3.100035406221976e-09
        ],
        [
          -2.6821525232789146e-08,
          1.8182316752469122e-08
        ],
        [
          6.984107459610698e-09,
          -2.2155652414928918e-08
        ],
        [
          5.925600489498866e-09,
          1.565080773780158e-08
        ],
        [
          -1.0288593407815629e-08,
          -6.2512719181636304e-09
        ],
        [
          8.563897434848436e-09,
          -9.845379846264982e-10
        ],
        [
          -4.380174287187375e-09,
          4.2706772018255234e-09
        ],
        [
          5.695983826777825e-10,
          -4.23313663792468e-09
        ],
        [
          1.555197912186654e-09,
          2.523533046519588e-09
        ],
        [
          -1.991261099398275e-09,
          -6.75884457992898e-10
        ],
        [
          1.418529884688344e-09,
          -4.661125886370542e-10
        ],
        [
          -5.927101371445313e-10,
          7.797595816103848e-10
        ],
        [
          -8.773946474148432e-12,
          -5.735611622946596e-10
        ],
        [
          2.5560514661366507e-10,
          2.360497598820405e-10
        ],
        [
          -2.4650291883626106e-10,
          -8.008013495636443e-12
        ],
        [
          1.4228923278115003e-10,
          -6.374139149190731e-11
        ],
        [
          -5.2890240639350585e-11,
          4.585935197512636e-11
        ],
        [
          1.040346748577136e-11,
          -1.4104070200965802e-11
        ]
      ]
    },
    "minus": {
      "coeffs": [
        [
          0.034996591716763656,
          -0.0232410833791403
        ],
        [
          0.04284478235983908,
          0.5526036314874277
        ],
        [
          -0.2198991820417952,
          0.0021662132894421254
        ],
        [
          -0.0763456048249643,
          0.938934459778665
        ],
        [
          -1.69088557358701,
          -0.07133327922392559
        ],
        [
          -0.021209462849510752,
          -1.7488202379384794
        ],
        [
          1.3825302283343317,
          -0.0037764628510489778
        ],
        [
          -0.025111802446919462,
          0.8290608184038478
        ],
        [
          -0.29039767970996466,
          0.053737833717295756
        ],
        [
          -0.09205654860737512,
          0.11719159307805152
        ],
        [
          -0.28190234587126917,
          0.03648036715602291
        ],
        [
          -0.18077898885453939,
          -0.14446915677950645
        ],
        [
          -0.09712432778646417,
          -0.13260930673709634
        ],
        [
          -0.048324916620092584,
          -0.16046038223555206
        ],
        [
          0.03172903619602696,
          -0.13367264454013977
        ],
        [
          0.05650594165669534,
          -0.08369468035931353
        ],
        [
          0.06928014176292481,
          -0.04921346363141479
        ],
        [
          0.06722497501223354,
          -0.010152548076642339
        ],
        [
          0.050025595634932925,
          0.012995752864560839
        ],
        [
          0.033869217282561606,
          0.024942589311460893
        ],
        [
          0.016830918814671865,
          0.02940342732653663
        ],
        [
          0.0037100481145697383,
          0.02608076514125709
        ],
        [
          -0.004458369341382682,
          0.02034732537843407
        ],
        [
          -0.009042256728232714,
          0.013454843260902394
        ],
        [
          -0.010061924341321903,
          0.007059433424713456
        ],
        [
          -0.009098354060074205,
          0.0022704848592014887
        ],
        [
          -0.007072726599175399,
          -0.0010056304463584677
        ],
        [
          -0.00469288537369189,
          -0.0027225956431553462
        ],
        [
          -0.0025792249002014964,
          -0.0032838242416294
        ],
        [
          -0.0009152371600851519,
          -0.0030944438395658844
        ],
        [
          0.00019580395095970186,
          -0.0024747174544929597
        ],
        [
          0.0008047289783022773,
          -0.0017274690713897898
        ],
        [
          0.0010328677679969978,
          -0.0010185675608108576
        ],
        [
          0.0009970474318930105,
          -0.0004477832666925714
        ],
        [
          0.0008192141030842543,
          -5.044041138836152e-05
        ],
        [
          0.0005872172660816669,
          0.0001862925575219871
        ],
        [
          0.0003608401354651529,
          0.00029153464285576935
        ],
        [
          0.00017468589425446206,
          0.0003055209440731598
        ],
        [
          4.050098361677158e-05,
          0.0002652639410724999
        ],
        [
          -4.2386990526125915e-05,
          0.0002002762604776357
        ],
        [
          -8.294303260442416e-05,
          0.0001318003471955582
        ],
        [
          -9.304733768288628e-05,
          7.207181053121945e-05
        ],
        [
          -8.415113639502349e-05,
          2.68132269746522e-05
        ],
        [
          -6.592096822865308e-05,
          -3.0675944748009083e-06
        ],
        [
          -4.524167432788016e-05,
          -1.9541798365111222e-05
        ],
        [
          -2.6427362151207775e-05,
          -2.580310357235721e-05
        ],
        [
          -1.1634280292281089e-05,
          -2.53087602840399e-05
        ],
        [
          -1.431889386277199e-06,
          -2.1067791247733346e-05
        ],
        [
          4.568241887723786e-06,
          -1.537170198276863e-05
        ],
        [
          7.253523644652413e-06,
          -9.748034298813271e-06
        ],
        [
          7.645082518699358e-06,
          -5.042199855676128e-06
        ],
        [
          6.678538016470803e-06,
          -1.5889716288755663e-06
        ],
        [
          5.0966094009552675e-06,
          6.211806554123212e-07
        ],
        [
          3.413521986929187e-06,
          1.7893237289603004e-06
        ],
        [
          1.935442171389732e-06,
          2.191826686803609e-06
        ],
        [
          8.025651951626345e-07,
          2.1045649085436676e-06
        ],
        [
          3.941752448887236e-08,
          1.758648496863141e-06
        ],
        [
          -3.9819297468375394e-07,
          1.3235148012480747e-06
        ],
        [
          -5.86427957838069e-07,
          9.068706736203579e-07
        ],
        [
          -6.072174470976043e-07,
          5.644993544657903e-07
        ],
        [
          -5.326965625609858e-07,
          3.143724664635318e-07
        ],
        [
          -4.1792205768327593e-07,
          1.506623051082717e-07
        ],
        [
          -2.994321242484516e-07,
          5.5677006266679745e-08
        ],
        [
          -1.9749562985690632e-07,
          8.530131505454588e-09
        ],
        [
          -1.2004478646996755e-07,
          -9.527993366825585e-09
        ],
        [
          -6.699628101341091e-08,
          -1.2609038543411125e-08
        ],
        [
          -3.405779940805929e-08,
          -9.783172636916921e-09
        ],
        [
          -1.5567938443283613e-08,
          -5.902182586406274e-09
        ],
        [
          -6.274398743190647e-09,
          -2.9221880189904237e-09
        ],
        [
          -2.1625885838073378e-09,
          -1.1865882303453954e-09
        ],
        [
          -6.057098184893708e-10,
          -3.8135944603263436e-10
        ],
        [
          -1.251290560956642e-10,
          -8.89845589901713e-11
        ],
        [
          -1.468327638887567e-11,
          -1.1692266780373788e-11
        ]
      ]
    }
  },
  {
    "case": 2,
    "beta": [
      -0.2,
      1.7874765499310743,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      0.5576871704811842,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.6397690588037537,
      1.8
    ],
    "plus_control": [
      -0.2,
      1.7874765499310743,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2
    ],
    "minus_control": [
      -0.2,
      0.5576871704811842,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.6397690588037537,
      1.8
    ],
    "plus": {
      "coeffs": [
        [
          -0.057214815915839115,
          -0.024064166809792446
        ],
        [
          0.2702283546897911,
          0.5163923346145188
        ],
        [
          -0.47738373610727675,
          0.11697923229366528
        ],
        [
          0.07671780248203898,
          0.6892327364050347
        ],
        [
          -1.4919708446584852,
          0.22875882043944995
        ],
        [
          -0.4856606998613366,
          -1.7087170129888143
        ],
        [
          1.6498847527481368,
          -0.28381114770669585
        ],
        [
          -0.24438874333950336,
          1.1211633358074637
        ],
        [
          -0.4279401981692882,
          -0.46261891890652906
        ],
        [
          0.3761551828444677,
          0.014666377056087646
        ],
        [
          -0.22214233151173585,
          0.18480704867901607
        ],
        [
          0.033294313635402126,
          -0.23168644911527128
        ],
        [
          0.09882533422531646,
          0.14539483669729575
        ],
        [
          -0.12433366388554089,
          -0.02580491770319416
        ],
        [
          0.08007671660824457,
          -0.05211199272609836
        ],
        [
          -0.018749398977455492,
          0.07251090114895842
        ],
        [
          -0.02512486156860666,
          -0.051970534911243586
        ],
        [
          0.039540703251434606,
          0.017006042135263747
        ],
        [
          -0.03043843497523869,
          0.01079412864015986
        ],
        [
          0.011742831716322998,
          -0.02219836992947196
        ],
        [
          0.004309492800265535,
          0.019175998161872123
        ],
        [
          -0.011859420343821288,
          -0.009131157037285334
        ],
        [
          0.01120304387610517,
          -0.0006637959338459246
        ],
        [
          -0.006033045338038296,
          0.006120624337065621
        ],
        [
          0.00042418488481857277,
          -0.0067228646018980985
        ],
        [
          0.0030632952018670796,
          0.00423328238669139
        ],
        [
          -0.0038330934833305614,
          -0.0009847435143138714
        ],
        [
          0.0026812087435238337,
          -0.0013434104322947102
        ],
        [
          -0.0008798140850301477,
          0.002156137644035074
        ],
        [
          -0.0005532571509552799,
          -0.001738286238875829
        ],
        [
          0.0011731744784559278,
          0.0007692746997001112
        ],
        [
          -0.0010555905816352377,
          0.00012309192911966993
        ],
        [
          0.0005502313429726186,
          -0.0006012564424175799
        ],
        [
          -2.346382932028931e-05,
          0.0006373345769491048
        ],
        [
          -0.00029944540999882256,
          -0.0003968762030318247
        ],
        [
          0.0003689420154992164,
          9.122863534836074e-05
        ],
        [
          -0.00025948335129939606,
          0.00012792255396892982
        ],
        [
          8.835277993889367e-05,
          -0.00020615379751630922
        ],
        [
          4.970197155689237e-05,
          0.00016872790972012966
        ],
        [
          -0.00011187957321647483,
          -7.774994885791098e-05
        ],
        [
          0.00010358254635382257,
          -8.121999389570065e-06
        ],
        [
          -5.662765677338257e-05,
          5.609719459888026e-05
        ],
        [
          5.625537364194792e-06,
          -6.203342410644157e-05
        ],
        [
          2.7161215663732708e-05,
          4.048430719524847e-05
        ],
        [
          -3.581721452161598e-05,
          -1.1235056941710744e-05
        ],
        [
          2.655184064696154e-05,
          -1.0805757654589188e-05
        ],
        [
          -1.0298931136551608e-05,
          1.9647886356669027e-05
        ],
        [
          -3.5920284231098703e-06,
          -1.7031471822604766e-05
        ],
        [
          1.0478536940453381e-05,
          8.608992557988429e-06
        ],
        [
          -1.0396911802251083e-05,
          -9.669934484123366e-08
        ],
        [
          6.168122000116777e-06,
          -5.047453659377742e-06
        ],
        [
          -1.1494926291967302e-06,
          6.104965948292815e-06
        ],
        [
          -2.3257730841241492e-06,
          -4.286561901392091e-06
        ],
        [
          3.474729684333429e-06,
          1.4742247759861151e-06
        ],
        [
          -2.761554282833385e-06,
          8.022537602192024e-07
        ],
        [
          1.2169382286855558e-06,
          -1.8395639794923858e-06
        ],
        [
          1.9991577576781732e-07,
          1.7155700700008718e-06
        ],
        [
          -9.606369109025073e-07,
          -9.482244768954941e-07
        ],
        [
          1.0145767169690917e-06,
          1.1115170549053174e-07
        ],
        [
          -6.245391233375815e-07,
          4.2319988163684037e-07
        ],
        [
          1.364850213004611e-07,
          -5.583339324357447e-07
        ],
        [
          1.9929183664581847e-07,
          4.0508871215695147e-07
        ],
        [
          -3.001116465391115e-07,
          -1.518395384688289e-07
        ],
        [
          2.228546309019937e-07,
          -4.8777709866307405e-08
        ],
        [
          -8.27939505838311e-08,
          1.333301454421552e-07
        ],
        [
          -2.4968124944406335e-08,
          -1.1921895940307554e-07
        ],
        [
          6.421075380126121e-08,
          6.149230402647365e-08
        ],
        [
          -5.072010488669277e-08,
          -9.209116917498525e-09
        ],
        [
          2.019265544903408e-08,
          -1.62552695144144e-08
        ],
        [
          1.2343113835883418e-09,
          1.8473328666046125e-08
        ],
        [
          -7.332720593299345e-09,
          -1.0910379055940782e-08
        ],
        [
          4.77193830778137e-09,
          3.92949282162997e-09
        ],
        [
          -1.3533510482583233e-09,
          -7.105458926082112e-10
        ]
      ]
    },
    "minus": {
      "coeffs": [
        [
          0.03973430150114016,
          -0.022949279816447194
        ],
        [
          0.03837594754095304,
          0.5502519426672687
        ],
        [
          -0.20732909265789493,
          0.007261686635136623
        ],
        [
          -0.09255475574867139,
          0.9551423926562981
        ],
        [
          -1.710578702532538,
          -0.0902592314894238
        ],
        [
          -0.005282751595855391,
          -1.7653089357570801
        ],
        [
          1.393549329770831,
          -0.0061610898568016164
        ],
        [
          0.0036245582020923536,
          0.8445039064212652
        ],
        [
          -0.30830585507196206,
          0.10885575853682626
        ],
        [
          -0.16529752163226394,
          0.12672428657063073
        ],
        [
          -0.34517065109770584,
          -0.013318012214893355
        ],
        [
          -0.20846483873060742,
          -0.23158498034470146
        ],
        [
          -0.06496608940169822,
          -0.23302577413802322
        ],
        [
          0.039315390238846296,
          -0.22895262388849114
        ],
        [
          0.14412660288498946,
          -0.1505846775916455
        ],
        [
          0.16647360557270924,
          -0.046263508472481674
        ],
        [
          0.1492807184118435,
          0.03201249387285971
        ],
        [
          0.1028558062405923,
          0.0904907265652969
        ],
        [
          0.041593803983412406,
          0.1099271186065594
        ],
        [
          -0.00929825484366159,
          0.09957857459714602
        ],
        [
          -0.0449246945684095,
          0.07160823690087469
        ],
        [
          -0.060357017589163606,
          0.03542497869920662
        ],
        [
          -0.05799951956670877,
          0.0029423103846248242
        ],
        [
          -0.044404153628977545,
          -0.02051091021978649
        ],
        [
          -0.02542387264525624,
          -0.032633690177169904
        ],
        [
          -0.007041508008258289,
          -0.034185990923366764
        ],
        [
          0.007093361986833582,
          -0.028336025162906456
        ],
        [
          0.015404274763178445,
          -0.01853057691561223
        ],
        [
          0.017947905281389488,
          -0.00808216791656657
        ],
        [
          0.016078445144669544,
          0.0006554885671841108
        ],
        [
          0.011574529294414682,
          0.006474241334529177
        ],
        [
          0.006198195100933142,
          0.00912533358669373
        ],
        [
          0.0013218942926112292,
          0.009111075146646894
        ],
        [
          -0.00224341413523584,
          0.007301443883312513
        ],
        [
          -0.004209460757123214,
          0.004642623920863226
        ],
        [
          -0.004708671114222706,
          0.001942435112554806
        ],
        [
          -0.004122915413772353,
          -0.0002531254437936915
        ],
        [
          -0.0029234196724331266,
          -0.0016776202620658205
        ],
        [
          -0.0015483464596863434,
          -0.0023063017337933713
        ],
        [
          -0.00032467144244335247,
          -0.0022798256575662177
        ],
        [
          0.000558700239102114,
          -0.0018205046786033447
        ],
        [
          0.0010424335944417117,
          -0.0011615913172852688
        ],
        [
          0.0011651868036292984,
          -0.0004973179282140649
        ],
        [
          0.0010230183617648974,
          4.1946369485125846e-05
        ],
        [
          0.0007314909682629302,
          0.00039372706749451
        ],
        [
          0.0003965113704882145,
          0.0005528391938803735
        ],
        [
          9.698457143246937e-05,
          0.00055306251362806
        ],
        [
          -0.0001214081082172584,
          0.0004474975614973629
        ],
        [
          -0.00024389037800770632,
          0.0002917699706962211
        ],
        [
          -0.00027902296390785645,
          0.00013243588992994476
        ],
        [
          -0.0002491855056979212,
          1.07316725599687e-06
        ],
        [
          -0.0001815964637314754,
          -8.674283502873114e-05
        ],
        [
          -0.00010143670820587553,
          -0.0001290212862745518
        ],
        [
          -2.770300266005666e-05,
          -0.00013313845367823285
        ],
        [
          2.8331877942600872e-05,
          -0.00011123968016229691
        ],
        [
          6.262954246710448e-05,
          -7.62754959611785e-05
        ],
        [
          7.664971521858507e-05,
          -3.9225262107789565e-05
        ],
        [
          7.513007164572361e-05,
          -7.645796751760082e-06
        ],
        [
          6.398687072604595e-05,
          1.4615279027026937e-05
        ],
        [
          4.871873527329652e-05,
          2.687438265988299e-05
        ],
        [
          3.346803413408788e-05,
          3.062097130473683e-05
        ],
        [
          2.0708467921624373e-05,
          2.8429731308084614e-05
        ],
        [
          1.1404871021025476e-05,
          2.303310580630904e-05
        ],
        [
          5.439133057766097e-06,
          1.6695937414498814e-05
        ],
        [
          2.1058955014450393e-06,
          1.092406228037497e-05
        ],
        [
          5.338239490610425e-07,
          6.454134486453323e-06
        ],
        [
          -4.0607520543485285e-08,
          3.4237753596022606e-06
        ],
        [
          -1.5390538882999052e-07,
          1.6119600767385725e-06
        ],
        [
          -1.1313650933305736e-07,
          6.60885207020548e-07
        ],
        [
          -5.5207910266103174e-08,
          2.2884717289356333e-07
        ],
        [
          -1.9546254931228737e-08,
          6.355085951722678e-08
        ],
        [
          -4.770714225388534e-09,
          1.2807871800780956e-08
        ],
        [
          -6.289648596589486e-10,
          1.4359173490709373e-09
        ]
      ]
    }
  },
  {
    "case": 3,
    "beta": [
      -0.1302261360137773,
      1.8,
      0.16808606653295932,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      0.5986647749679379,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus_control": [
      -0.1302261360137773,
      1.8,
      0.16808606653295932,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2
    ],
    "minus_control": [
      -0.2,
      0.5986647749679379,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus": {
      "coeffs": [
        [
          -0.07470699962458598,
          -0.016002771204703076
        ],
        [
          0.31695563055454734,
          0.4898317818811455
        ],
        [
          -0.5331587762688264,
          0.1708861806492298
        ],
        [
          0.10029519433752523,
          0.6040773812904522
        ],
        [
          -1.4380148671905035,
          0.30928789572033916
        ],
        [
          -0.6038265136850549,
          -1.7073399597635506
        ],
        [
          1.7308212242233127,
          -0.398028283810025
        ],
        [
          -0.20082718541929845,
          1.2599779148999783
        ],
        [
          -0.5570096669259584,
          -0.508768983765128
        ],
        [
          0.48010575424255275,
          -0.05089778070158553
        ],
        [
          -0.23646153394367586,
          0.28932847517000243
        ],
        [
          -0.023561688440977772,
          -0.2978265700832536
        ],
        [
          0.17031898980641497,
          0.1478142322015688
        ],
        [
          -0.16706245650905385,
          0.015236186844164813
        ],
        [
          0.08160204244479617,
          -0.10102221498766899
        ],
        [
          0.008144134021093704,
          0.10192831787493033
        ],
        [
          -0.057461197823539756,
          -0.053557064949444656
        ],
        [
          0.059361320208413136,
          -0.0006249164513805494
        ],
        [
          -0.03233049629215746,
          0.03240157257849004
        ],
        [
          0.0010402297830322928,
          -0.03599550323935244
        ],
        [
          0.018088780009529046,
          0.021350838842031112
        ],
        [
          -0.021133621276972846,
          -0.0027680784821928037
        ],
        [
          0.013239204234998376,
          -0.009563022522632726
        ],
        [
          -0.002473206952725195,
          0.012535337981395965
        ],
        [
          -0.005086689914318191,
          -0.008604995019334576
        ],
        [
          0.007307954392675045,
          0.002363910075063074
        ],
        [
          -0.005347026423268412,
          0.0024291721507949614
        ],
        [
          0.0017752396070587542,
          -0.004204039323990593
        ],
        [
          0.0011578175375932204,
          0.0033860649290438634
        ],
        [
          -0.002400762982060415,
          -0.001387697978520743
        ],
        [
          0.0020810754659424174,
          -0.00042573984437527994
        ],
        [
          -0.00096859931913486,
          0.0013243255317442232
        ],
        [
          -0.00012669456945830365,
          -0.001278617237564218
        ],
        [
          0.0007289732340139868,
          0.0006881102790670693
        ],
        [
          -0.0007710080716853501,
          -3.116578130336225e-05
        ],
        [
          0.000458605304024625,
          -0.0003772854737150057
        ],
        [
          -7.019276656562663e-05,
          0.00045787132532878273
        ],
        [
          -0.00019425370399720103,
          -0.0003064919370580087
        ],
        [
          0.0002689533629121083,
          8.183096100078972e-05
        ],
        [
          -0.00019706604083415924,
          8.907065906499748e-05
        ],
        [
          6.820886704061892e-05,
          -0.0001533812117095126
        ],
        [
          3.9068852239183934e-05,
          0.00012565754006767482
        ],
        [
          -8.690187349800188e-05,
          -5.453526271965229e-05
        ],
        [
          7.823024440200906e-05,
          -1.1964513298166003e-05
        ],
        [
          -3.923267625579892e-05,
          4.6950421299833435e-05
        ],
        [
          -1.2418437019492374e-06,
          -4.7835782970597156e-05
        ],
        [
          2.5172711598549094e-05,
          2.7762679177564093e-05
        ],
        [
          -2.8815419530529675e-05,
          -3.6779655407666577e-06
        ],
        [
          1.8635198499304176e-05,
          -1.2469960010475236e-05
        ],
        [
          -4.474162558523902e-06,
          1.6879442095424443e-05
        ],
        [
          -6.0133383308234215e-06,
          -1.2295497967297902e-05
        ],
        [
          9.77769798884798e-06,
          4.239315219614631e-06
        ],
        [
          -7.860149377209428e-06,
          2.4563136820497818e-06
        ],
        [
          3.330382839475864e-06,
          -5.4473567337617835e-06
        ],
        [
          8.306247723477035e-07,
          4.905545215531717e-06
        ],
        [
          -2.9769693792857928e-06,
          -2.4591802852490006e-06
        ],
        [
          2.9828310478943085e-06,
          -7.651541759019679e-08
        ],
        [
          -1.7009802301505283e-06,
          1.5579683566445437e-06
        ],
        [
          2.0816141138012543e-07,
          -1.752820912605054e-06
        ],
        [
          7.555498326404382e-07,
          1.0919578753899169e-06
        ],
        [
          -9.831546069151012e-07,
          -2.2211258691401439e-07
        ],
        [
          6.832187888948791e-07,
          -3.7203090808998e-07
        ],
        [
          -2.1827473513860085e-07,
          5.313288826002464e-07
        ],
        [
          -1.2701930802718813e-07,
          -3.7092058164447087e-07
        ],
        [
          2.4928969304369295e-07,
          1.1378810704213616e-07
        ],
        [
          -1.991897777781033e-07,
          6.708958058862457e-08
        ],
        [
          8.749344188326641e-08,
          -1.1831471781289259e-07
        ],
        [
          -2.9709315475810183e-10,
          8.166106660156638e-08
        ],
        [
          -3.420518053964642e-08,
          -2.5771967742844894e-08
        ],
        [
          3.0960925406964855e-08,
          -7.256737714036008e-09
        ],
        [
          -1.6004138508900283e-08,
          1.3275662309609426e-08
        ],
        [
          5.06264870752426e-09,
          -7.225268493816196e-09
        ],
        [
          -7.844690896788796e-10,
          1.7580851408385096e-09
        ]
      ]
    },
    "minus": {
      "coeffs": [
        [
          0.03750779775727863,
          -0.024780608436456145
        ],
        [
          0.04740920401226622,
          0.5522638917666377
        ],
        [
          -0.2165169751568143,
          0.010741607127561474
        ],
        [
          -0.08950959939403705,
          0.9501505983427398
        ],
        [
          -1.711800111548886,
          -0.08192674428176357
        ],
        [
          -0.01807581447797386,
          -1.7773776614027998
        ],
        [
          1.4160448688174017,
          -0.01428304897428658
        ],
        [
          0.004998785855950391,
          0.8656623903540845
        ],
        [
          -0.3196641026342274,
          0.11440484592856906
        ],
        [
          -0.18163912689893194,
          0.1319848736807591
        ],
        [
          -0.3728221403245519,
          -0.02903618286591147
        ],
        [
          -0.2149259219882776,
          -0.2693943322404048
        ],
        [
          -0.04730111492920287,
          -0.2670367620113626
        ],
        [
          0.07502591703005945,
          -0.25197152104418163
        ],
        [
          0.1915233746926069,
          -0.15044405974772215
        ],
        [
          0.20774653984645292,
          -0.02099619169698901
        ],
        [
          0.17384031332827182,
          0.07318376207169064
        ],
        [
          0.10535537633892118,
          0.13729533067400096
        ],
        [
          0.022705013871729064,
          0.1495898998585291
        ],
        [
          -0.04190081765853568,
          0.12336196927163474
        ],
        [
          -0.0819137268166075,
          0.07636101471720254
        ],
        [
          -0.09249884536828928,
          0.022748787216329915
        ],
        [
          -0.07877771880572527,
          -0.021281270902058416
        ],
        [
          -0.051366984735997656,
          -0.048919955301790656
        ],
        [
          -0.019653059301501505,
          -0.05832639682665742
        ],
        [
          0.007635116450283633,
          -0.052217646797027326
        ],
        [
          0.025678655540046287,
          -0.036559969889232415
        ],
        [
          0.03314791142006027,
          -0.017376814397171928
        ],
        [
          0.03132769811991173,
          8.570820349894002e-05
        ],
        [
          0.023334924925088017,
          0.01252220097185392
        ],
        [
          0.012658870270320106,
          0.018736496730482603
        ],
        [
          0.002373265185870466,
          0.019189947964554633
        ],
        [
          -0.005429891295321816,
          0.01548315934535691
        ],
        [
          -0.00982741117245687,
          0.009622626756790674
        ],
        [
          -0.010886391842661589,
          0.0034769505998585343
        ],
        [
          -0.00936998730219775,
          -0.0015775697832369178
        ],
        [
          -0.006357997656540717,
          -0.004811077918656854
        ],
        [
          -0.0029213129564979474,
          -0.006092564414831998
        ],
        [
          9.916265539475561e-05,
          -0.00573938878409599
        ],
        [
          0.002202643278898619,
          -0.004314163716716921
        ],
        [
          0.0032290624959040435,
          -0.0024318713439008934
        ],
        [
          0.0032896528153660387,
          -0.0006167265964644601
        ],
        [
          0.002661689238405711,
          0.00077960706384018
        ],
        [
          0.001680346999650445,
          0.0015979896794579207
        ],
        [
          0.0006521406416532066,
          0.00184595091403698
        ],
        [
          -0.0001995572696359231,
          0.0016454076548906853
        ],
        [
          -0.0007550323649225607,
          0.0011726889762873017
        ],
        [
          -0.0009911310130847717,
          0.0006059317825908668
        ],
        [
          -0.0009565678377948054,
          8.820308112482617e-05
        ],
        [
          -0.0007400260187418001,
          -0.00029085850275680473
        ],
        [
          -0.00043988540299335786,
          -0.0004968364361559783
        ],
        [
          -0.00014123832802940233,
          -0.0005405413575598901
        ],
        [
          9.733362588702775e-05,
          -0.0004618808999057845
        ],
        [
          0.0002474963766794477,
          -0.00031280185927060457
        ],
        [
          0.0003075537162737909,
          -0.00014307599061218237
        ],
        [
          0.00029446198878102216,
          9.03625283914381e-06
        ],
        [
          0.00023444917027843536,
          0.00012083051869935714
        ],
        [
          0.00015461350053223166,
          0.0001847228556350638
        ],
        [
          7.697274067154946e-05,
          0.00020482515749019513
        ],
        [
          1.549299288210863e-05,
          0.00019219844429717683
        ],
        [
          -2.4166330496830155e-05,
          0.00016022224736869157
        ],
        [
          -4.2973397463015886e-05,
          0.00012104869231244058
        ],
        [
          -4.5904102938425666e-05,
          8.356624853259188e-05
        ],
        [
          -3.930399344457477e-05,
          5.2817543961838246e-05
        ],
        [
          -2.8882275728113057e-05,
          3.0492135074583302e-05
        ],
        [
          -1.8626931113015975e-05,
          1.5982520688943487e-05
        ],
        [
          -1.0591123752850802e-05,
          7.530554785915168e-06
        ],
        [
          -5.277061555302107e-06,
          3.14222827140159e-06
        ],
        [
          -2.2680950938470713e-06,
          1.1355653713401657e-06
        ],
        [
          -8.173227439596347e-07,
          3.434405170789578e-07
        ],
        [
          -2.348236234681336e-07,
          8.21056629275804e-08
        ],
        [
          -4.873535237335634e-08,
          1.390562979007623e-08
        ],
        [
          -5.602246374748394e-09,
          1.2588598675703184e-09
        ]
      ]
    }
  },
  {
    "case": 4,
    "beta": [
      -0.11140348294606822,
      1.8,
      0.618574009400569,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      0.6320833699112625,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus_control": [
      -0.11140348294606822,
      1.8,
      0.618574009400569,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2
    ],
    "minus_control": [
      -0.2,
      0.6320833699112625,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus": {
      "coeffs": [
        [
          -0.09058073891975708,
          -0.012838996061055968
        ],
        [
          0.3576467724803237,
          0.47638846670357454
        ],
        [
          -0.5766428067733944,
          0.20681432551707432
        ],
        [
          0.10536944695680854,
          0.5390533617332675
        ],
        [
          -1.36248461733186,
          0.3674418092887625
        ],
        [
          -0.7377071843238907,
          -1.6788884120957719
        ],
        [
          1.8067802964582511,
          -0.5400180860369254
        ],
        [
          -0.12574283987288548,
          1.409044560922546
        ],
        [
          -0.7249415216273308,
          -0.5305778807320093
        ],
        [
          0.5979870603647949,
          -0.16764219521902854
        ],
        [
          -0.22420663555372886,
          0.4391837451536886
        ],
        [
          -0.13017926548497255,
          -0.3721297471292506
        ],
        [
          0.2794855749684983,
          0.11804582759939
        ],
        [
          -0.2119365015133364,
          0.10334958621494121
        ],
        [
          0.0538167060395578,
          -0.1803996230395421
        ],
        [
          0.0722626634218756,
          0.130275551785408
        ],
        [
          -0.11156469504765022,
          -0.03006602593294138
        ],
        [
          0.07674736144719084,
          -0.04749488228162357
        ],
        [
          -0.014921536698908097,
          0.07021290533560326
        ],
        [
          -0.030963313858750986,
          -0.047592896612261
        ],
        [
          0.043239677934342816,
          0.00910653127357968
        ],
        [
          -0.028623930913728956,
          0.01920964913160482
        ],
        [
          0.005034221241615069,
          -0.02680733221756255
        ],
        [
          0.012036194469053836,
          0.017877118222719545
        ],
        [
          -0.016469678959999113,
          -0.003371072773548689
        ],
        [
          0.01093178387999589,
          -0.007231560101474037
        ],
        [
          -0.0020642929367673556,
          0.010128027326686535
        ],
        [
          -0.004415494038981121,
          -0.00686346096006572
        ],
        [
          0.006210305623655199,
          0.0014528677376964647
        ],
        [
          -0.004245153249216644,
          0.0025893123705833182
        ],
        [
          0.0009459031388309032,
          -0.0037965454298737856
        ],
        [
          0.0015472281961575846,
          0.0026726269007411197
        ],
        [
          -0.0023224411689172155,
          -0.0006721066274070355
        ],
        [
          0.0016645090009649182,
          -0.0008860962241852186
        ],
        [
          -0.0004485238383165687,
          0.0014119324176170844
        ],
        [
          -0.0005176406069111161,
          -0.0010482443279820754
        ],
        [
          0.0008608506539643477,
          0.0003155541018374128
        ],
        [
          -0.0006550411967092081,
          0.0002881157029342533
        ],
        [
          0.00021161668677778457,
          -0.0005201973589616901
        ],
        [
          0.0001635311453555855,
          0.00041182429197437397
        ],
        [
          -0.0003157259886926323,
          -0.00014654548338251396
        ],
        [
          0.00025752577889794797,
          -8.736198907514143e-05
        ],
        [
          -9.79111792719732e-05,
          0.00018943985398537836
        ],
        [
          -4.74378087732574e-05,
          -0.00016138084196085502
        ],
        [
          0.00011428739180197656,
          6.670583658918029e-05
        ],
        [
          -0.0001007818976762943,
          2.3601634468756938e-05
        ],
        [
          4.425388394704282e-05,
          -6.798602434314718e-05
        ],
        [
          1.175222403329406e-05,
          6.285473043416021e-05
        ],
        [
          -4.0685652095380705e-05,
          -2.9666197505859415e-05
        ],
        [
          3.912433836788448e-05,
          -4.962072100610351e-06
        ],
        [
          -1.9511401571296788e-05,
          2.3941519345076337e-05
        ],
        [
          -1.8747833861889986e-06,
          -2.4208586767774227e-05
        ],
        [
          1.4154118022165246e-05,
          1.281339758921275e-05
        ],
        [
          -1.4965152923829356e-05,
          3.130978633928722e-07
        ],
        [
          8.332339838031021e-06,
          -8.20807844438075e-06
        ],
        [
          -3.007108890452482e-07,
          9.088983828432657e-06
        ],
        [
          -4.735512464244738e-06,
          -5.248398863235184e-06
        ],
        [
          5.520867625075736e-06,
          3.990286521904378e-07
        ],
        [
          -3.349317568364452e-06,
          2.682922849692589e-06
        ],
        [
          4.55393218387154e-07,
          -3.180778483761717e-06
        ],
        [
          1.4528306855596884e-06,
          1.9028094560887316e-06
        ],
        [
          -1.8449000095668542e-06,
          -2.419564071590022e-07
        ],
        [
          1.1733260433462048e-06,
          -7.833057273319541e-07
        ],
        [
          -2.435329166768843e-07,
          9.253946451820383e-07
        ],
        [
          -3.568466195254173e-07,
          -5.249928487488679e-07
        ],
        [
          4.806062267207969e-07,
          6.589335303607507e-08
        ],
        [
          -3.0517048222855895e-07,
          1.6979469231042004e-07
        ],
        [
          8.133993570902169e-08,
          -1.7421316365908304e-07
        ],
        [
          4.635741675492769e-08,
          8.127266512203205e-08
        ],
        [
          -6.863313327007009e-08,
          -6.835495627985976e-09
        ],
        [
          4.188404201413118e-08,
          -1.647251852474081e-08
        ],
        [
          -1.4760376572242225e-08,
          1.0954623689276702e-08
        ],
        [
          2.539257590035408e-09,
          -2.7431097140256186e-09
        ]
      ]
    },
    "minus": {
      "coeffs": [
        [
          0.03523589232729305,
          -0.025807298314651048
        ],
        [
          0.053684720823093994,
          0.5538828732915216
        ],
        [
          -0.22452021048177684,
          0.011969078574722415
        ],
        [
          -0.08466367368156842,
          0.9438296779726233
        ],
        [
          -1.7084923059186403,
          -0.07345095401111396
        ],
        [
          -0.028815538385853184,
          -1.7811271964897757
        ],
        [
          1.4272032970390518,
          -0.018761957496110874
        ],
        [
          0.00014605730177447322,
          0.8752001534238615
        ],
        [
          -0.32267351335400113,
          0.1065304358220311
        ],
        [
          -0.1758967830415071,
          0.1334774344424866
        ],
        [
          -0.37603083331637466,
          -0.02694256286665925
        ],
        [
          -0.21390973051588769,
          -0.27214305059501004
        ],
        [
          -0.04615765461088525,
          -0.26501998371690005
        ],
        [
          0.07376457940457269,
          -0.25211748301260595
        ],
        [
          0.19218893577993587,
          -0.15063750088522965
        ],
        [
          0.20735935474988237,
          -0.020367579116522955
        ],
        [
          0.17354312406705635,
          0.07280765651133676
        ],
        [
          0.10544498837847377,
          0.13734652982500228
        ],
        [
          0.022478170426144112,
          0.14950721148317353
        ],
        [
          -0.04183983213583656,
          0.12317028235438708
        ],
        [
          -0.081872974856622,
          0.07634884280696243
        ],
        [
          -0.09246696714186871,
          0.0226697802056021
        ],
        [
          -0.07868433432576312,
          -0.021284119671494055
        ],
        [
          -0.05133104340096499,
          -0.04889015134114295
        ],
        [
          -0.019617109359485796,
          -0.05830194838838303
        ],
        [
          0.00764849659229264,
          -0.05217112812651732
        ],
        [
          0.025667853494803,
          -0.036529511559993545
        ],
        [
          0.03313388130032319,
          -0.017355404841063567
        ],
        [
          0.03130521839316986,
          9.648849963284158e-05
        ],
        [
          0.023315681735026957,
          0.012519434622195146
        ],
        [
          0.012645296889065698,
          0.018728509771549055
        ],
        [
          0.0023653183077304,
          0.019177850971392487
        ],
        [
          -0.005430835915259747,
          0.01547128612131402
        ],
        [
          -0.009824219442145683,
          0.009613620704249187
        ],
        [
          -0.010880619552590986,
          0.0034712836224599147
        ],
        [
          -0.009363581101194184,
          -0.0015793547818366254
        ],
        [
          -0.006352633774763406,
          -0.004809986757143012
        ],
        [
          -0.0029176103070256555,
          -0.006089666115956295
        ],
        [
          0.00010086641251082688,
          -0.005735773511199371
        ],
        [
          0.00220263809733287,
          -0.004310841428835814
        ],
        [
          0.0032278830357744676,
          -0.002429383002948773
        ],
        [
          0.003287875867255356,
          -0.0006153341289907288
        ],
        [
          0.0026598734520919005,
          0.0007799588959951326
        ],
        [
          0.0016788623930776617,
          0.0015975558252908008
        ],
        [
          0.0006511866569014766,
          0.001845052594850951
        ],
        [
          -0.00019994826483847564,
          0.0016443709096677164
        ],
        [
          -0.0007549547634723036,
          0.00117176223207031
        ],
        [
          -0.000990739899113729,
          0.0006052659482488371
        ],
        [
          -0.0009560370369234717,
          8.785177245921446e-05
        ],
        [
          -0.0007395070316471692,
          -0.0002909223499253875
        ],
        [
          -0.0004394886094978837,
          -0.0004966878031122357
        ],
        [
          -0.0001410297765396408,
          -0.0005402750982117222
        ],
        [
          9.732667871876176e-05,
          -0.00046158659230129915
        ],
        [
          0.0002472728746535814,
          -0.0003125478842837713
        ],
        [
          0.0003071278686318705,
          -0.00014290324040784882
        ],
        [
          0.0002938558393708763,
          9.113906526502093e-06
        ],
        [
          0.000233690025242502,
          0.00012082028398340046
        ],
        [
          0.00015373525586885936,
          0.0001846451244544105
        ],
        [
          7.601788221821344e-05,
          0.0002047056839279846
        ],
        [
          1.451270738118855e-05,
          0.00019206204701496715
        ],
        [
          -2.5115844115642747e-05,
          0.00016008885952197648
        ],
        [
          -4.3838179859634106e-05,
          0.00012093160683206708
        ],
        [
          -4.6641157500448416e-05,
          8.347217109606744e-05
        ],
        [
          -3.988850133767693e-05,
          5.274778799365413e-05
        ],
        [
          -2.9310623782760578e-05,
          3.044432568064269e-05
        ],
        [
          -1.8914588735341195e-05,
          1.5952324303334904e-05
        ],
        [
          -1.076625569973657e-05,
          7.513107034963754e-06
        ],
        [
          -5.372342817360903e-06,
          3.133117598699601e-06
        ],
        [
          -2.3135003733420543e-06,
          1.1313450717215442e-06
        ],
        [
          -8.357041738477022e-07,
          3.417556718401356e-07
        ],
        [
          -2.4083653669571735e-07,
          8.155351866504155e-08
        ],
        [
          -5.018266954911889e-08,
          1.3769489161476878e-08
        ],
        [
          -5.798257388076056e-09,
          1.2391673265904087e-09
        ]
      ]
    }
  }
]
```


# Complete source: reproduce_wall.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=256;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r

# Standalone whole-boundary verification of exact decimal-rational trial fields.
from fractions import Fraction
NJ=20;CELLS=512;RHO=I.rat(1,64)
import sys
CASE=int(sys.argv[1])
source=json.loads((out/'FROZEN_ENDPOINTS.json').read_text(encoding='utf-8'))[CASE]
def dec(v):
 f=Fraction(str(v));return I.rat(f.numerator,f.denominator)
def crabs(c):return c.r.abs()+c.i.abs()
def jzero():return [C() for _ in range(NJ+1)]
def jc(c):r=jzero();r[0]=cc(c);return r
def ja(a,b):return [x+y for x,y in zip(a,b)]
def js(a,c):return [x*c for x in a]
def jm(a,b):return [sum((a[j]*b[n-j] for j in range(n+1)),C()) for n in range(NJ+1)]
def ji(a):
 b=jzero();b[0]=C(1)/a[0]
 for n in range(1,NJ+1):b[n]=-sum((a[j]*b[n-j] for j in range(1,n+1)),C())/a[0]
 return b
def exp_ireal(q):
 term=C(1);s=C(1)
 for m in range(1,121):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # |q|<10 at every real center; absolute tail <=3^10*10^121/121!
 tail=I.rat(3**10*10**121,math.factorial(121))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def je(a):
 if a[0].r.l!=0 or a[0].r.h!=0:raise ValueError('exponent constant is not pure imaginary')
 b=jzero();b[0]=exp_ireal(a[0].i)
 for n in range(1,NJ+1):b[n]=sum((a[j]*j*b[n-j] for j in range(1,n+1)),C()).scale(I.rat(1,n))
 return b
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw
def radial_jet(pw,x0):
 return [C(sum((pw[m]*math.comb(m,j)*power(x0,m-j) for m in range(j,9)),I())) if j<=8 else C() for j in range(NJ+1)]
def power(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def cauchy_bound(co,h):
 # Every radius graph in beta box[-.2,1.8] has |r(z)|>28/5 on the rho tube.
 # |exp(ir)|,|exp(ir z)|<2 and |P_n(z)|<=(5/4)^n there.
 K=I(2)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K
records=[]
for side in ['plus','minus']:
 row=source;beta=[dec(v) for v in row[side+'_control']];co=[C(dec(z[0]),dec(z[1])) for z in row[side]['coeffs']];M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 K=cauchy_bound(co,hc);ratio=I.rat(64,CELLS)
 rem=K*power(ratio,NJ+1)/(1-ratio)
 # Sum_(m>NJ) m ratio^(m-1) =ratio^NJ[(NJ+1)-NJ ratio]/(1-ratio)^2
 drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
 maxv=0;maxd=0;largest_cell=None
 for cell in range(CELLS):
  x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
  rj=radial_jet(pw,x0);invr=ji(rj);eir=je(js(rj,C(0,1)))
  p=je(js(jm(rj,xj),C(0,1)))
  R0=js(jm(eir,invr),C(0,-1)/hc[0]);R1=js(jm(eir,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1)/hc[1])
  P0=jc(1);P1=xj
  val=ja(p,ja(js(R0,co[0]),js(jm(R1,P1),co[1])))
  for n in range(1,M):
   R2=ja(js(jm(invr,R1),(2*n+1)*hc[n]/hc[n+1]),js(R0,-hc[n-1]/hc[n+1]))
   P2=js(ja(js(jm(xj,P1),2*n+1),js(P0,-n)),I.rat(1,n+1))
   val=ja(val,js(jm(R2,P2),co[n+1]));R0,R1=R1,R2;P0,P1=P1,P2
  delta=I.rat(1,CELLS)
  vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
  db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
  if vb.h>maxv:maxv=vb.h;largest_cell=cell
  maxd=max(maxd,db.h)
 records.append({'side':side,'M':M,'K':K.record(),'tail_value':rem.record(),'tail_derivative':drem.record(),'sup_value_upper':I(0,maxv,True).record(),'sup_dmu_upper':I(0,maxd,True).record(),'largest_cell':largest_cell})
 print(json.dumps(records[-1]),flush=True)
result={'scope':'Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder','dyadic_bits':P,'cells':CELLS,'jet_order':NJ,'rho':'1/64','source':'FROZEN_ENDPOINTS.json','case':CASE,'records':records}
(out/f'TRACE_{CASE:02d}.json').write_text(json.dumps(result,indent=2),encoding='utf-8')

```


# Complete source: reproduce_norms.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=256;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw

from fractions import Fraction
N=72
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def dec(v):
 q=Fraction(str(v));return I.rat(q.numerator,q.denominator)
ha=hconstants(N)
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
etail=I.rat(81*4**101,math.factorial(101));mom=[]
for r in range(2*N+1):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
 mom.append(C(v.r.enlarge(2*etail),v.i.enlarge(2*etail)))
def osc(poly):return sum((v*mom[n] for n,v in enumerate(poly)),C())
def ataninv(q):
 r=I(0)
 for n in range(160):r=r+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return r.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)
def normpair(fp,fm):
 a=integ(pmul(fp,[v.conj() for v in fp])).r+integ(pmul(fm,[v.conj() for v in fm])).r
 cross=(e4*osc(pmul(fp,[v.conj() for v in fm]))).r
 return (2*pi*(a-2*cross)).sqrt()
def trialpoly(data):
 co=[C(dec(z[0]),dec(z[1]))*cip(-(n+1))/ha[n] for n,z in enumerate(data['coeffs'])]
 return pcomb(Ps,co)

source=json.loads((out/'FROZEN_ENDPOINTS.json').read_text(encoding='utf-8'))
records=[]
for data in source:
 fp=trialpoly(data['plus']);fm=trialpoly(data['minus']);nn=normpair(fp,fm)
 fn=4*pi*nn
 records.append({'case':data['case'],'trial_FF1_norm':nn.record(),'trial_f_norm':fn.record()})
 print(json.dumps(records[-1]),flush=True)
rec={'scope':'EXACT outward all-angle norms of decimal-rational entire outgoing trial fields; physical response discrepancy separate','records':records}
(out/'ALL_ANGLE_NORMS.json').write_text(json.dumps(rec,indent=2))

```


# Complete source: reproduce_aggregate.py

```python
"""Combine exact continuous wall and entire angular intervals. No float tests."""
import json,math
from fractions import Fraction
from pathlib import Path
out=Path(__file__).resolve().parent
def bounds(v):
 d=1<<v['denominator_power_two']
 return Fraction(int(v['lo_num']),d),Fraction(int(v['hi_num']),d)
def rec(x):return {'numerator':str(x.numerator),'denominator':str(x.denominator),'display':float(x)}
norms=json.loads((out/'ALL_ANGLE_NORMS.json').read_text())['records']
records=[]
for nn in norms:
 case=nn['case'];path=out/f'TRACE_{case:02d}.json'
 if not path.exists():raise RuntimeError('missing continuous wall output '+str(path))
 tr=json.loads(path.read_text());err=Fraction(0);side=[]
 for sr in tr['records']:
  b=bounds(sr['sup_value_upper'])[1];b1=bounds(sr['sup_dmu_upper'])[1]
  ee=Fraction(45056,7)*(Fraction(40,29)*b1+8*b)
  err+=ee;side.append({'side':sr['side'],'b':rec(b),'b1':rec(b1),'f_error_upper':rec(ee)})
 lo,hi=bounds(nn['trial_f_norm'])
 records.append({'case':case,'trial_norm_lower':rec(lo),'trial_norm_upper':rec(hi),'physical_normalized_f_lower':rec(lo-err),'physical_normalized_f_upper':rec(hi+err),'sum_f_error_upper':rec(err),'side_bounds':side})
checks=[]
for a,b in zip(records,records[1:]):
 low=Fraction(int(a['physical_normalized_f_lower']['numerator']),int(a['physical_normalized_f_lower']['denominator']))
 high=Fraction(int(b['physical_normalized_f_upper']['numerator']),int(b['physical_normalized_f_upper']['denominator']))
 checks.append({'from_case':a['case'],'to_case':b['case'],'strict_actual_decrease':high<low,'certified_absolute_decrease_lower':rec(low-high)})
record={'scope':'Author exact endpoint certificate; fixed complete physical original-p fields; full f=4pi FF1; all quantities divide by k physically; independent proof audit required','records':records,'checks':checks}
(out/'PHYSICAL_NORM_ENCLOSURES.json').write_text(json.dumps(record,indent=2))
print(json.dumps({'records':[{k:v for k,v in x.items() if k in ['case','physical_normalized_f_lower','physical_normalized_f_upper','sum_f_error_upper']} for x in records],'checks':checks},indent=2))
if not all(c['strict_actual_decrease'] for c in checks):raise SystemExit(2)

```


# Actual exact arithmetic returns

```json
{
  "scope": "Author exact endpoint certificate; fixed complete physical original-p fields; full f=4pi FF1; all quantities divide by k physically; independent proof audit required",
  "records": [
    {
      "case": 0,
      "trial_norm_lower": {
        "numerator": "22049508830826442460646493792264332279318478172408350350090369913110053048560369",
        "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
        "display": 190.42327482006058
      },
      "trial_norm_upper": {
        "numerator": "2756188603853305307580811724033041534914809771551056659799353891218785152238023",
        "denominator": "14474011154664524427946373126085988481658748083205070504932198000989141204992",
        "display": 190.42327482006058
      },
      "physical_normalized_f_lower": {
        "numerator": "639432160032312809829673779263840004064639391289623984694971363751165821587840333",
        "denominator": "3357970587882169667283558565251949327744829555303576357144269936229480759558144",
        "display": 190.42220391679928
      },
      "physical_normalized_f_upper": {
        "numerator": "79929919019452606610977857585936408516979042838757915066387433311472984017453963",
        "denominator": "419746323485271208410444820656493665968103694412947044643033742028685094944768",
        "display": 190.42434572332192
      },
      "sum_f_error_upper": {
        "numerator": "109743092468918733964255121631837023818228461248030323772086457083643201",
        "denominator": "102477129757146291115831255043089273917994066018785899571053159674971947008",
        "display": 0.0010709032613324706
      },
      "side_bounds": [
        {
          "side": "plus",
          "b": {
            "numerator": "148062624622619657292047464864185654799101438817964836446906071421",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 1.2786937829506204e-12
          },
          "b1": {
            "numerator": "206128031880493012650440737759537533319578121260663391841985720186911",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 1.780156427249819e-09
          },
          "f_error_upper": {
            "numerator": "2846068432670432841612600929516559889114427507079854333533944411765851",
            "denominator": "179334977075006009452704696325406229356489615532875324249343029431200907264",
            "display": 1.5870124607538652e-05
          }
        },
        {
          "side": "minus",
          "b": {
            "numerator": "1075304008427896700240614850089788955766977752486883870388534416059",
            "denominator": "14474011154664524427946373126085988481658748083205070504932198000989141204992",
            "display": 7.42920533180161e-11
          },
          "b1": {
            "numerator": "13710421776768025709169479974679341559200439845155387662422506947430117",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 1.1840551342560613e-07
          },
          "f_error_upper": {
            "numerator": "26097150812129289875287429231199756109349707541651477554154117997877207",
            "denominator": "24735858906897380614166165010400859221584774556258665413702486818096676864",
            "display": 0.0010550331367249319
          }
        }
      ]
    },
    {
      "case": 1,
      "trial_norm_lower": {
        "numerator": "21768839887928041396336966361518015056507184117563288740006106795230990183175637",
        "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
        "display": 187.99937052100984
      },
      "trial_norm_upper": {
        "numerator": "21768839887928041396336966361518015056507184117563397771252774078503534193584169",
        "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
        "display": 187.99937052100984
      },
      "physical_normalized_f_lower": {
        "numerator": "4419012622281813397136932151056542300366627589418244353175409968211649849409785831",
        "denominator": "23505794115175187670984909956763645294213806887125034500009889553606365316907008",
        "display": 187.9967381926879
      },
      "physical_normalized_f_upper": {
        "numerator": "4419136372216971409775876191719771812575289162312473008610142849156458599072454787",
        "denominator": "23505794115175187670984909956763645294213806887125034500009889553606365316907008",
        "display": 188.00200284933177
      },
      "sum_f_error_upper": {
        "numerator": "1888274157074167464356089221641726816735426242164948908377417609898613735",
        "denominator": "717339908300024037810818785301624917425958462131501296997372117724803629056",
        "display": 0.0026323283219374513
      },
      "side_bounds": [
        {
          "side": "plus",
          "b": {
            "numerator": "22786309701748360711038784891277131629063983421466433045133289338925",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 1.9678641133288266e-10
          },
          "b1": {
            "numerator": "33921737810067932326906626471406646415216054735048203110296991877869099",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 2.9295384540946696e-07
          },
          "f_error_upper": {
            "numerator": "117060275771787125315417864269230184864159651321193685200483254536369845",
            "denominator": "44833744268751502363176174081351557339122403883218831062335757357800226816",
            "display": 0.0026109859366213253
          }
        },
        {
          "side": "minus",
          "b": {
            "numerator": "139307647742202958848169759806244466190460696228154792537442908675",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 1.2030843269153868e-12
          },
          "b1": {
            "numerator": "138775505326760877868462065278778790219609673306846943553328118443899",
            "denominator": "57896044618658097711785492504343953926634992332820282019728792003956564819968",
            "display": 2.3969773106406277e-09
          },
          "f_error_upper": {
            "numerator": "15309744725573459309403393334043858908871821025849945169685537316696215",
            "denominator": "717339908300024037810818785301624917425958462131501296997372117724803629056",
            "display": 2.1342385316125798e-05
          }
        }
      ]
    },
    {
      "case": 2,
      "trial_norm_lower": {
        "numerator": "21448024841299070286401400622224619248466711786462894179343296843596050350258539",
        "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
        "display": 185.22875770331154
      },
      "trial_norm_upper": {
        "numerator": "21448024841299070286401400622224619248466711786463015909342991958647461997502431",
        "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
        "display": 185.22875770331154
      },
      "physical_normalized_f_lower": {
        "numerator": "4347884819110974201602369823627565183451946552989445442862832322391612705155188697",
        "denominator": "23505794115175187670984909956763645294213806887125034500009889553606365316907008",
        "display": 184.97076924127435
      },
      "physical_normalized_f_upper": {
        "numerator": "4360013266456448334676598828995630231425538432314514305140484304463820301440288213",
        "denominator": "23505794115175187670984909956763645294213806887125034500009889553606365316907008",
        "display": 185.48674616534873
      },
      "sum_f_error_upper": {
        "numerator": "92532709850113930314857523865242370403990778541901787473402967199486022145",
        "denominator": "358669954150012018905409392650812458712979231065750648498686058862401814528",
        "display": 0.257988462037198
      },
      "side_bounds": [
        {
          "side": "plus",
          "b": {
            "numerator": "2145411627334886941296442823239503829117582751967844419280101452379555",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 1.852813643372355e-08
          },
          "b1": {
            "numerator": "417356943709809649696102520192931929168854149435189254221918946559342821",
            "denominator": "14474011154664524427946373126085988481658748083205070504932198000989141204992",
            "display": 2.8834919308135844e-05
          },
          "f_error_upper": {
            "numerator": "184321441541436074800558674145503450555784334649361014227394688849419919285",
            "denominator": "717339908300024037810818785301624917425958462131501296997372117724803629056",
            "display": 0.2569513272700067
          }
        },
        {
          "side": "minus",
          "b": {
            "numerator": "1106683287554407331282908757533935490103556349579958555816094961495",
            "denominator": "14474011154664524427946373126085988481658748083205070504932198000989141204992",
            "display": 7.646002726740733e-11
          },
          "b1": {
            "numerator": "13475525509853581484489810942401157251390511975244230275941870458370723",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 1.1637690967157053e-07
          },
          "f_error_upper": {
            "numerator": "743978158791785829156373584981290252197222434442560719411245549552125005",
            "denominator": "717339908300024037810818785301624917425958462131501296997372117724803629056",
            "display": 0.0010371347671913167
          }
        }
      ]
    },
    {
      "case": 3,
      "trial_norm_lower": {
        "numerator": "10611154160819395101327443411050708754456398739865282077483388043604808320782307",
        "denominator": "57896044618658097711785492504343953926634992332820282019728792003956564819968",
        "display": 183.27943179385608
      },
      "trial_norm_upper": {
        "numerator": "2652788540204848775331860852762677188614099684966336537171556420636746708152675",
        "denominator": "14474011154664524427946373126085988481658748083205070504932198000989141204992",
        "display": 183.27943179385608
      },
      "physical_normalized_f_lower": {
        "numerator": "2151813227718946098734577121068191278134687432268227677190723316493764503858272513",
        "denominator": "11752897057587593835492454978381822647106903443562517250004944776803182658453504",
        "display": 183.08789885381915
      },
      "physical_normalized_f_upper": {
        "numerator": "539078840393432078101091225954599119043652614029272463180427067478762478070126977",
        "denominator": "2938224264396898458873113744595455661776725860890629312501236194200795664613376",
        "display": 183.470964733893
      },
      "sum_f_error_upper": {
        "numerator": "137394221642523610528191612249914490964447749293492708642850119507543045687",
        "denominator": "717339908300024037810818785301624917425958462131501296997372117724803629056",
        "display": 0.19153294003692756
      },
      "side_bounds": [
        {
          "side": "plus",
          "b": {
            "numerator": "790035286034424719160723636961086265654064161655453469749733606837383",
            "denominator": "57896044618658097711785492504343953926634992332820282019728792003956564819968",
            "display": 1.3645755789331087e-08
          },
          "b1": {
            "numerator": "1224373911790453041690817473023013576699204966071444304547932162536885313",
            "denominator": "57896044618658097711785492504343953926634992332820282019728792003956564819968",
            "display": 2.114779895336538e-05
          },
          "f_error_upper": {
            "numerator": "4224536650294993673650451991028520827324994975093595400436652122506863587",
            "denominator": "22416872134375751181588087040675778669561201941609415531167878678900113408",
            "display": 0.18845343922075397
          }
        },
        {
          "side": "minus",
          "b": {
            "numerator": "16517138499999189049754050977439563308159295977630600054699107285151",
            "denominator": "57896044618658097711785492504343953926634992332820282019728792003956564819968",
            "display": 2.8528958426766564e-10
          },
          "b1": {
            "numerator": "39972925431287517977516462772331237248314626539344136473497337397736083",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 3.452129216648203e-07
          },
          "f_error_upper": {
            "numerator": "2209048833083812971377148537001824490047910090497655828877251587323410903",
            "denominator": "717339908300024037810818785301624917425958462131501296997372117724803629056",
            "display": 0.003079500816173591
          }
        }
      ]
    },
    {
      "case": 4,
      "trial_norm_lower": {
        "numerator": "21020748214947238723926172080533116205644795459935817579714567398977855823866047",
        "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
        "display": 181.53872473848503
      },
      "trial_norm_upper": {
        "numerator": "5255187053736809680981543020133279051411198864983988389445439188534073030460957",
        "denominator": "28948022309329048855892746252171976963317496166410141009864396001978282409984",
        "display": 181.53872473848503
      },
      "physical_normalized_f_lower": {
        "numerator": "4261100178785193108736603962157899469856089835205511291191939197254567992729866101",
        "denominator": "23505794115175187670984909956763645294213806887125034500009889553606365316907008",
        "display": 181.27871612872906
      },
      "physical_normalized_f_upper": {
        "numerator": "1068330899120846453294355475634636427408924280382114562429953651456901010062309631",
        "denominator": "5876448528793796917746227489190911323553451721781258625002472388401591329226752",
        "display": 181.79873334824097
      },
      "sum_f_error_upper": {
        "numerator": "186514552279551764538847967233981930230824071089467696841979514707542099455",
        "denominator": "717339908300024037810818785301624917425958462131501296997372117724803629056",
        "display": 0.2600086097559526
      },
      "side_bounds": [
        {
          "side": "plus",
          "b": {
            "numerator": "2141317965800247026563845741637087462934437253191554200226898611473645",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 1.8492782882702893e-08
          },
          "b1": {
            "numerator": "3338909390302354902986840430971267451096779421374390984549476788766931693",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 2.883538428483876e-05
          },
          "f_error_upper": {
            "numerator": "92161548448859899232875045247500970355499476829679804970046802019620667935",
            "denominator": "358669954150012018905409392650812458712979231065750648498686058862401814528",
            "display": 0.25695363490166717
          }
        },
        {
          "side": "minus",
          "b": {
            "numerator": "16338794245324159549346554564278663179646329764925903490531742824425",
            "denominator": "57896044618658097711785492504343953926634992332820282019728792003956564819968",
            "display": 2.8220916217925316e-10
          },
          "b1": {
            "numerator": "39655113292789986532825338857599631503936419485782985008344571206886917",
            "denominator": "115792089237316195423570985008687907853269984665640564039457584007913129639936",
            "display": 3.4246824246790063e-07
          },
          "f_error_upper": {
            "numerator": "2191455381831966073097876738979989519825117430108086901885910668300763585",
            "denominator": "717339908300024037810818785301624917425958462131501296997372117724803629056",
            "display": 0.003054974854285397
          }
        }
      ]
    }
  ],
  "checks": [
    {
      "from_case": 0,
      "to_case": 1,
      "strict_actual_decrease": true,
      "certified_absolute_decrease_lower": {
        "numerator": "7111093501152282378980032890888526984648322089361860531832087137712769005303443",
        "denominator": "2938224264396898458873113744595455661776725860890629312501236194200795664613376",
        "display": 2.4202010674674996
      }
    },
    {
      "from_case": 1,
      "to_case": 2,
      "strict_actual_decrease": true,
      "certified_absolute_decrease_lower": {
        "numerator": "1017230272851121766557471070015725326570502708685000828188373512893612896025821",
        "denominator": "405272312330606683982498447530407677486444946329741974138101544027695953739776",
        "display": 2.509992027339143
      }
    },
    {
      "from_case": 2,
      "to_case": 3,
      "strict_actual_decrease": true,
      "certified_absolute_decrease_lower": {
        "numerator": "5036299423359653827662859427253175871817948679323676774202254651644697227738983",
        "denominator": "3357970587882169667283558565251949327744829555303576357144269936229480759558144",
        "display": 1.4998045073813422
      }
    },
    {
      "from_case": 3,
      "to_case": 4,
      "strict_actual_decrease": true,
      "certified_absolute_decrease_lower": {
        "numerator": "15151429477253192145866169798918423316838871503998552330816013579962483733653251",
        "denominator": "11752897057587593835492454978381822647106903443562517250004944776803182658453504",
        "display": 1.289165505578178
      }
    }
  ]
}
```


## Actual continuous-wall output case0

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 256,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "CERT_INPUTS.json",
  "case": 0,
  "records": [
    {
      "side": "plus",
      "M": 72,
      "K": {
        "lo_num": "1145777265782992666943884295475401509823630000592616624585908329429883725136775723",
        "hi_num": "1156773122926641489554050963820705782928155142933819174143654733532033654103701563",
        "denominator_power_two": 256,
        "display_lo": 9895.125593897172,
        "display_hi": 9990.087669597462
      },
      "tail_value": {
        "lo_num": "141971908656733928352366928761719779133181806539673476415886061",
        "hi_num": "143334392337132134852725721830495076343324471624958831591616719",
        "denominator_power_two": 256,
        "display_lo": 1.2260933332480263e-15,
        "display_hi": 1.2378599719655106e-15
      },
      "tail_derivative": {
        "lo_num": "1536866192910381450689850913406868283370854938907185335555740319738",
        "hi_num": "1551615273391217807228592042489656414998822165978982917526621203117",
        "denominator_power_two": 256,
        "display_lo": 1.3272635488600349e-11,
        "display_hi": 1.3400011033665505e-11
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "148062624622619657292047464864185654799101438817964836446906071421",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.2786937829506204e-12
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "206128031880493012650440737759537533319578121260663391841985720186911",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.780156427249819e-09
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 72,
      "K": {
        "lo_num": "1994736012454015092822017989207558505007033089145696513398300627630641584970636045301",
        "hi_num": "1994747008312322623374189785116616732216937836519282781563330690890629210932867926928",
        "denominator_power_two": 256,
        "display_lo": 17226876.426469844,
        "display_hi": 17226971.388555598
      },
      "tail_value": {
        "lo_num": "247165384941453187711906677974724587512502888933145360458852778744",
        "hi_num": "247166747425277801129802111598765030915763795398714374200471273244",
        "denominator_power_two": 256,
        "display_lo": 2.134561925339192e-12,
        "display_hi": 2.134573691979155e-12
      },
      "tail_derivative": {
        "lo_num": "2675600601331936678865348632887532906192488415971146119161432594588700",
        "hi_num": "2675615350413978665487412115501145568953273908590425774202130171607201",
        "denominator_power_two": 256,
        "display_lo": 2.3106937779214658e-08,
        "display_hi": 2.3107065154773206e-08
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "8602432067423173601924918800718311646135822019895070963108275328472",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 7.42920533180161e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13710421776768025709169479974679341559200439845155387662422506947430117",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.1840551342560613e-07
      },
      "largest_cell": 511
    }
  ]
}
```


## Actual continuous-wall output case1

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 256,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "CERT_INPUTS.json",
  "case": 1,
  "records": [
    {
      "side": "plus",
      "M": 72,
      "K": {
        "lo_num": "4344589047418337597742702474558626060872828118479661843976164252947230844804768465",
        "hi_num": "4355584904560247208327970063402361214176417791158839385457729869436367518246545039",
        "denominator_power_two": 256,
        "display_lo": 37520.603316121975,
        "display_hi": 37615.56539180724
      },
      "tail_value": {
        "lo_num": "538332901002021698578710723852727563071586253513649209460920997",
        "hi_num": "539695384682204401369834260324226345927703210895457846285423380",
        "denominator_power_two": 256,
        "display_lo": 4.649133671806431e-15,
        "display_hi": 4.6609003105220536e-15
      },
      "tail_derivative": {
        "lo_num": "5827530558047028033071483401523469117044645706607183213730107086983",
        "hi_num": "5842279638525531531171508701475510798431091215544887680017748850584",
        "denominator_power_two": 256,
        "display_lo": 5.0327536159257725e-11,
        "display_hi": 5.0454911704302734e-11
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "22786309701748360711038784891277131629063983421466433045133289338925",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.9678641133288266e-10
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "33921737810067932326906626471406646415216054735048203110296991877869099",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 2.9295384540946696e-07
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 72,
      "K": {
        "lo_num": "64239940971439064329884780946505242114030627388802643595072391616841813898193376856",
        "hi_num": "64250936828582643198327326527182181909186387803167274264388713518754374609660647996",
        "denominator_power_two": 256,
        "display_lo": 554786.9581986653,
        "display_hi": 554881.920274365
      },
      "tail_value": {
        "lo_num": "7959895264179977107899371953471136504832859332300640688146751147",
        "hi_num": "7961257747860366646461386838153443171033965220145710575929636915",
        "denominator_power_two": 256,
        "display_lo": 6.874299718235631e-14,
        "display_hi": 6.875476382107371e-14
      },
      "tail_derivative": {
        "lo_num": "86167003362643135046883258449461262827173535537773335540715459286726",
        "hi_num": "86181752443123877571751149863987901389752821217394480657377738111870",
        "denominator_power_two": 256,
        "display_lo": 7.441527649271759e-10,
        "display_hi": 7.442801404722402e-10
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "139307647742202958848169759806244466190460696228154792537442908675",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.2030843269153868e-12
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "277551010653521755736924130557557580439219346613693887106656236887798",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 2.3969773106406277e-09
      },
      "largest_cell": 0
    }
  ]
}
```


## Actual continuous-wall output case2

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 256,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "CERT_INPUTS.json",
  "case": 2,
  "records": [
    {
      "side": "plus",
      "M": 72,
      "K": {
        "lo_num": "57470987747488323586593025826027708663353684342018648410359231375767419597378451247",
        "hi_num": "57481983604675763408504904247415871506555782657920307637362021238973290803172959531",
        "denominator_power_two": 256,
        "display_lo": 496329.1372150768,
        "display_hi": 496424.09929115523
      },
      "tail_value": {
        "lo_num": "7121162259510245412047607082586276945532629052447578532719347381",
        "hi_num": "7122524743196069709585477543117634322317459183675847410391585674",
        "denominator_power_two": 256,
        "display_lo": 6.149955758130769e-14,
        "display_hi": 6.151132422007203e-14
      },
      "tail_derivative": {
        "lo_num": "77087598768092622334759924898579674546382928439752530127905895321146",
        "hi_num": "77102347848632196901935592329611694058275398157460144767118970852269",
        "denominator_power_two": 256,
        "display_lo": 6.657414964687388e-10,
        "display_hi": 6.658688720143112e-10
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "2145411627334886941296442823239503829117582751967844419280101452379555",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.852813643372355e-08
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "3338855549678477197568820161543455433350833195481514033775351572474742568",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 2.8834919308135844e-05
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 72,
      "K": {
        "lo_num": "1992285673841605653087697548359482245430292079922185106109764922094674758163820656662",
        "hi_num": "1992296669698749301910095725622590271916698622352251330979499509407138698945179862454",
        "denominator_power_two": 256,
        "display_lo": 17205714.88919602,
        "display_hi": 17205809.851271722
      },
      "tail_value": {
        "lo_num": "246861766376093252743404074864816887455152233763986568031474648361",
        "hi_num": "246863128859773650949878166300891129432601164238555015729820025740",
        "denominator_power_two": 256,
        "display_lo": 2.1319398242322877e-12,
        "display_hi": 2.131951590871005e-12
      },
      "tail_derivative": {
        "lo_num": "2672313886987834617126312453850909209114516523671406597021860422041607",
        "hi_num": "2672328636068315453482566847088046603412112260191534981706120324342566",
        "denominator_power_two": 256,
        "display_lo": 2.3078553160146548e-08,
        "display_hi": 2.3078680535691613e-08
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "8853466300435258650263270060271483920828450796639668446528759691960",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 7.646002726740733e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13475525509853581484489810942401157251390511975244230275941870458370723",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.1637690967157053e-07
      },
      "largest_cell": 511
    }
  ]
}
```


## Actual continuous-wall output case3

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 256,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "CERT_INPUTS.json",
  "case": 3,
  "records": [
    {
      "side": "plus",
      "M": 72,
      "K": {
        "lo_num": "93990767340799115351573878257929212814028177534409486241368885462559029420216626519",
        "hi_num": "94001763197942764178940665441294922364289780413814448262307405973364496901400836098",
        "denominator_power_two": 256,
        "display_lo": 811720.1093778072,
        "display_hi": 811815.0714535075
      },
      "tail_value": {
        "lo_num": "11646285045082742786237233886260687105553123354775832191925439802",
        "hi_num": "11647647528763140993326979913166518674391515868517855803680962135",
        "denominator_power_two": 256,
        "display_lo": 1.0057928069001027e-13,
        "display_hi": 1.0059104732872775e-13
      },
      "tail_derivative": {
        "lo_num": "126072699368027131052844662137898546587199067904499065739334589505647",
        "hi_num": "126087448448507967415763604271443731295813072350401291625675512381145",
        "denominator_power_two": 256,
        "display_lo": 1.0887850819380312e-09,
        "display_hi": 1.0889124574830963e-09
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1580070572068849438321447273922172531308128323310906939499467213674766",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.3645755789331087e-08
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "2448747823580906083381634946046027153398409932142888609095864325073770626",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 2.114779895336538e-05
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 72,
      "K": {
        "lo_num": "6531972383635739506537453420099695626869053220638670424711304611159760981394872229948",
        "hi_num": "6531983379494003173163339964734953520386824506180315831131175619760293750986471093484",
        "denominator_power_two": 256,
        "display_lo": 56411214.50230028,
        "display_hi": 56411309.46438565
      },
      "tail_value": {
        "lo_num": "809368988451792866843828258077373685887718095620810081699014229545",
        "hi_num": "809370350935612045134389724449605608829872937349227599114880795483",
        "denominator_power_two": 256,
        "display_lo": 6.989847007535972e-12,
        "display_hi": 6.989858774175888e-12
      },
      "tail_derivative": {
        "lo_num": "8761534924131865182565418583438724060261103773394643535832071751147529",
        "hi_num": "8761549673213848333157645108556187802098921671510724364361315308342842",
        "denominator_power_two": 256,
        "display_lo": 7.56660924061494e-08,
        "display_hi": 7.566621978170745e-08
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "33034276999998378099508101954879126616318591955261200109398214570302",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 2.8528958426766564e-10
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "39972925431287517977516462772331237248314626539344136473497337397736083",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.452129216648203e-07
      },
      "largest_cell": 511
    }
  ]
}
```


## Actual continuous-wall output case4

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 256,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "CERT_INPUTS_EXTENDED.json",
  "case": 4,
  "records": [
    {
      "side": "plus",
      "M": 72,
      "K": {
        "lo_num": "203677526827618722305268477490566165649862247980471162429373816320118469599272997161",
        "hi_num": "203688522685927991956226091241973709963189727841669417046087526181349567519615842902",
        "denominator_power_two": 256,
        "display_lo": 1758993.4525680859,
        "display_hi": 1759088.4146538528
      },
      "tail_value": {
        "lo_num": "25237441951197580650710599054646393916614550579555304002448192779",
        "hi_num": "25238804435022409558283947033846057288581917100623424700152679659",
        "denominator_power_two": 256,
        "display_lo": 2.1795480258995393e-13,
        "display_hi": 2.1796656922991873e-13
      },
      "tail_derivative": {
        "lo_num": "273198914470563981626892336280697877917912026388054673727073465150833",
        "hi_num": "273213663552608300955503481490959833871369050030977232868395636247351",
        "denominator_power_two": 256,
        "display_lo": 2.359391874436621e-09,
        "display_hi": 2.359519249995189e-09
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "2141317965800247026563845741637087462934437253191554200226898611473645",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.8492782882702893e-08
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "3338909390302354902986840430971267451096779421374390984549476788766931693",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 2.883538428483876e-05
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 72,
      "K": {
        "lo_num": "6547255564890560585779662101189496660508241082975034501558526199515731048167442113125",
        "hi_num": "6547266560748825991622541750683298275316975351168869599983779675742848043785570223779",
        "denominator_power_two": 256,
        "display_lo": 56543202.631674975,
        "display_hi": 56543297.593760364
      },
      "tail_value": {
        "lo_num": "811262709402531924198198770816816736143497375646255310300126981220",
        "hi_num": "811264071886351317993085076959816511531242222913189672735835427682",
        "denominator_power_two": 256,
        "display_lo": 7.006201500862869e-12,
        "display_hi": 7.0062132675027865e-12
      },
      "tail_derivative": {
        "lo_num": "8782034723955179869720387151059300714001379590995806056186060304138719",
        "hi_num": "8782049473037165353177716398815293711113058669067122948747237909700457",
        "denominator_power_two": 256,
        "display_lo": 7.584313213276924e-08,
        "display_hi": 7.58432595083273e-08
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "32677588490648319098693109128557326359292659529851806981063485648850",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 2.8220916217925316e-10
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "39655113292789986532825338857599631503936419485782985008344571206886917",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.4246824246790063e-07
      },
      "largest_cell": 511
    }
  ]
}
```


## Actual all-angle output

```json
{
  "scope": "EXACT outward all-angle norms of decimal-rational entire outgoing trial fields; physical response discrepancy separate",
  "records": [
    {
      "case": 0,
      "trial_FF1_norm": {
        "lo_num": "1754644161587213055132368024899170851398447832253402200757132834209951691387924",
        "hi_num": "1754644161587213055132368024899170851398447832253410391531352369315544066971627",
        "denominator_power_two": 256,
        "display_lo": 15.153402733679545,
        "display_hi": 15.153402733679545
      },
      "trial_f_norm": {
        "lo_num": "22049508830826442460646493792264332279318478172408350350090369913110053048560369",
        "hi_num": "22049508830826442460646493792264332279318478172408453278394831129750281217904184",
        "denominator_power_two": 256,
        "display_lo": 190.42327482006058,
        "display_hi": 190.42327482006058
      }
    },
    {
      "case": 1,
      "trial_FF1_norm": {
        "lo_num": "1732309236769884333667933823677193310792062617453612035823730057806283796058617",
        "hi_num": "1732309236769884333667933823677193310792062617453620712254659342742397988756535",
        "denominator_power_two": 256,
        "display_lo": 14.960514558291733,
        "display_hi": 14.960514558291733
      },
      "trial_f_norm": {
        "lo_num": "21768839887928041396336966361518015056507184117563288740006106795230990183175637",
        "hi_num": "21768839887928041396336966361518015056507184117563397771252774078503534193584169",
        "denominator_power_two": 256,
        "display_lo": 187.99937052100984,
        "display_hi": 187.99937052100984
      }
    },
    {
      "case": 2,
      "trial_FF1_norm": {
        "lo_num": "1706779586525255510877873273596465362600262289269742062965548181110765736896670",
        "hi_num": "1706779586525255510877873273596465362600262289269751749931135207347056232632684",
        "denominator_power_two": 256,
        "display_lo": 14.740036195626509,
        "display_hi": 14.740036195626509
      },
      "trial_f_norm": {
        "lo_num": "21448024841299070286401400622224619248466711786462894179343296843596050350258539",
        "hi_num": "21448024841299070286401400622224619248466711786463015909342991958647461997502431",
        "denominator_power_two": 256,
        "display_lo": 185.22875770331154,
        "display_hi": 185.22875770331154
      }
    },
    {
      "case": 3,
      "trial_FF1_norm": {
        "lo_num": "1688817636604539235150134812652076470436506682141083759457271806516117246335982",
        "hi_num": "1688817636604539235150134812652076470436506682141093956705913260224912128755575",
        "denominator_power_two": 256,
        "display_lo": 14.584913768533038,
        "display_hi": 14.584913768533038
      },
      "trial_f_norm": {
        "lo_num": "21222308321638790202654886822101417508912797479730564154966776087209616641564614",
        "hi_num": "21222308321638790202654886822101417508912797479730692297372451365093973665221400",
        "denominator_power_two": 256,
        "display_lo": 183.27943179385608,
        "display_hi": 183.27943179385608
      }
    },
    {
      "case": 4,
      "trial_FF1_norm": {
        "lo_num": "1672777992949494121219801579980151992609880874520854437882529160245021817375351",
        "hi_num": "1672777992949494121219801579980151992609880874520865258673301794115316444661722",
        "denominator_power_two": 256,
        "display_lo": 14.446392702364419,
        "display_hi": 14.446392702364419
      },
      "trial_f_norm": {
        "lo_num": "21020748214947238723926172080533116205644795459935817579714567398977855823866047",
        "hi_num": "21020748214947238723926172080533116205644795459935953557781756754136292121843828",
        "denominator_power_two": 256,
        "display_lo": 181.53872473848503,
        "display_hi": 181.53872473848503
      }
    }
  ]
}
```


# Final scoped theorem

## Statement

# Scoped theorem: finite nonrigid original-plane full-response contractions

Fix the original k>0,d∈S² and SAME coefficient-one incident exp(ikx·d). Choose O∈SO(3), Oe3=d and y=k O^T x. For each listed exact decimal-rational pair beta^j, let D±^j be the COMPLETE physical radial solid whose normalized wall is y=±2e3+[6+sum_(l=0)^8 beta±,l^j B_l^8((omega3+1)/2)]omega. Let f±^j be its physical full far field in the convention s=e^(ikr)f/(4pi r)+O(r^−2), and R_j=f+^j−f−^j on the ENTIRE sphere.

beta_plus^0 = [-0.03787222063511271, 0.8769244502230195, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^0 = [-0.2, 0.6123484839476737, -0.2, -0.2, -0.2, -0.2, -0.2, 1.6397690588037537, 1.8]

beta_plus^1 = [-0.08988175332977397, 1.2883089412752744, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^1 = [-0.2, 0.6041324670397217, -0.2, -0.2, -0.2, -0.2, -0.2, 1.1397690588037537, 1.8]

beta_plus^2 = [-0.2, 1.7874765499310743, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^2 = [-0.2, 0.5576871704811842, -0.2, -0.2, -0.2, -0.2, -0.2, 1.6397690588037537, 1.8]

beta_plus^3 = [-0.1302261360137773, 1.8, 0.16808606653295932, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^3 = [-0.2, 0.5986647749679379, -0.2, -0.2, -0.2, -0.2, -0.2, 1.8, 1.8]

beta_plus^4 = [-0.11140348294606822, 1.8, 0.618574009400569, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^4 = [-0.2, 0.6320833699112625, -0.2, -0.2, -0.2, -0.2, -0.2, 1.8, 1.8]

Every individual obstacle is bounded, real analytic, with connected exterior. The two are distinct and mutually noncontained at every retained endpoint and along every straight coefficient segment. All intermediate geometries lie inside B_(10/k); they contain closed B_(7/(2k)); their union contains closed B_(5/k). Their boundaries have reach>3/(20k). The fixed physical closed balls k^−1 O closed B_(1/4)(±7.5e3) have own clearance>=1/(20k), opposite clearance>=29/(20k), and d_H(closure D+,closure D−)>=17/(10k).

The full physical residual norm bounds are:

case 0: 9521/50 < k ||R_0||_2 < 19043/100
case 1: 18799/100 < k ||R_1||_2 < 18801/100
case 2: 18497/100 < k ||R_2||_2 < 18549/100
case 3: 4577/25 < k ||R_3||_2 < 4587/25
case 4: 18127/100 < k ||R_4||_2 < 909/5

Consequently each retained step strictly reduces the COMPLETE actual residual, while retaining non-diagonality and the same incidence. The cumulative maximum material-speed integral over all these coefficient segments is at most 1818574009400569/1000000000000000/k. In particular it is less than 1819/1000/k.

This theorem is only a finite construction and finite-response correction result. It asserts no exact equal-data pair, original-class uniqueness, near-root, uniform shape inverse, higher regularity summability or convergent infinite correction. The chosen subclass can be subject to additional classical uniqueness exclusions; finite residual decreases do not overcome those exclusions. No geometric reduction of the original arbitrary smooth class is asserted. The sphere calibration, finite optimizer optimality and auxiliary incidences are not premises.

## Proof

The exact endpoint coefficients all lie in the stated convex box, so the complete geometry proof applies to every endpoint and intervening segment. The supplied outgoing trials are exact Helmholtz solutions off their own centers. The direct theorem identifies their differences from the actual physical solutions as whole-wall outgoing corrections. The continuous jet returns bound those corrections through the full signed Green estimate, and the all-angle moment returns bound the whole trial far fields. The exact aggregation compares the resulting rational physical norm intervals. Every successive upper bound is below the preceding lower bound, as the recorded integer comparisons show. The rational hundredth bounds displayed in the statement contain those exact intervals strictly. Bernstein positivity gives the exact cumulative material-cost sum. Finally the proved scaling returns every field, length and norm to the unchanged original k,d and coefficient-one incidence. This proves precisely the stated finite contractions and geometry bounds.

## Scope and first open arrow

No original terminal alternative follows. The first unproved arrow is from these finite actual residual decreases to uniform affordable residual-directed real corrections, with sufficient admissibility/distinctness and C∞ endpoint control to reach exact equality. A theorem excluding zero on this selected class would constrain its use further, without refuting these finite decreases.


# Additional whole-wall metric proof

# Integrated whole-wall norm repair on the same geometries

For the zonal radial surface X=c+r(mu)omega, set s=sqrt(r²+(1−mu²)r_mu²). Its surface measure after azimuthal integration is2pi r s dmu. On the full box, r s <=(39/5)sqrt((39/5)²+64)<128. For a zonal composed trace b(mu), the exact metric gives

||b||²_(L²Gamma)=2pi integral r s |b|² dmu <=256pi integral |b|²dmu,

||grad_Gamma b||²=2pi integral [r(1−mu²)/s]|b_mu|²dmu <=2pi integral (1−mu²)|b_mu|²dmu.

The entire-wall Taylor-jet certificate gives valid cellwise upper bounds vb,db on |b|,|b_mu|. A cell centered at x0 of half-width delta=1/512 has integrals2delta and2delta(1−x0²−delta²/3) for these two weights. Summing their products with vb²,db² and using pi<22/7 yields the exact outward squared upper bounds in whole_trace_refined.py. Outward integer square roots give q>=||b||₂ and G>=||grad_Gamma b||₂. The two polar cells are included, and the angular metric suppresses their derivative weight exactly; no caps are removed.

The already proved full outgoing multiplier gives ||partial_nu e||₂<=8G+7q, and because partial_r e=(omega·nu)partial_nu e+omega_T·grad_Gamma b, also ||partial_r e||₂<=9G+7q. These are complete physical feedback bounds. The complete signed Green far-field estimate in current f normalization is

||f_e||₂<=sqrt(4pi A)[8G+8q]< (8448/7)(G+q),

because A<512pi, sqrt(2048)=32sqrt2<48 and pi<22/7. This direct estimate needs no new reciprocal theorem. Its pointwise companion is |f_e(hat x)|<=sqrt(A)[8G+8q]<328(G+q), since A<512pi<41². Thus point errors can be enclosed without applying point evaluation to an arbitrary L² function.

All these inequalities apply to each entire actual exterior separately. They add no smallness, auxiliary-incidence or nonresonance assumption, and do not turn a trial normal derivative into the actual q. Their q/G bounds are the input to A1's explicit source correction for the actual real shape derivative.


# Additive precision boundary

# Preserved L96 interval-precision failure and repair

The L96,Q320 floating outgoing fields improved the actual sampled wall defects at unchanged geometry. The first exact whole-wall run retained the older fixed-point precision P=256, and returned valid but unusable huge Cauchy majorants: K.upper about5.33e39, value-tail bound about6.61e20 and derivative-tail bound about7.16e24. Those real outputs are preserved in TRACE_REFINED_00/01.json and their logs. They are not numerical evidence of a large physical residual or of an unstable direct PDE.

The reason is identifiable in the exact upper-majorant arithmetic. At n=96, the available analytic bound6^(n+1)/(2n−1)!! for1/|h_n(6)| is smaller than the lattice spacing2^−256. Its outward upper endpoint becomes one lattice unit. Multiplication by the large finite inverse-power majorant then inflates the bound by many orders of magnitude. The arithmetic remained enclosing; it lost useful relative resolution in this small reciprocal factor.

The repair changes only the interval precision to P=512, with separate source/output names whole_trace_refined_p512.py and TRACE_REFINED_P512_00/01.json. Exact geometry, exact outgoing coefficients, cell cover, jet order and mathematical error proof remain unchanged. The new larger departure begins directly with this precision. This is neither a new model/runtime nor a change to the physical problem. Mixed 256-bit angular norm intervals and512-bit wall intervals are combined as exact rational numbers, so no bit-precision assumption is hidden in the physical aggregator.

Lower and upper entries of a computed majorant are enclosures of that MAJORANT; its lower endpoint is not a lower bound on the unknown physical error. Only its outward upper endpoint is used in the physical norm enclosure.


# Exact retained three-field fixture

Local cases0,1,2 here mean global endpoints4,5,6. Only the coefficients are reused; all physical error statements use the complete wall bounds.

```json
[
  {
    "case": 0,
    "beta": [
      -0.11140348294606822,
      1.8,
      0.618574009400569,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      0.6320833699112625,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus_control": [
      -0.11140348294606822,
      1.8,
      0.618574009400569,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2
    ],
    "minus_control": [
      -0.2,
      0.6320833699112625,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus": {
      "coeffs": [
        [
          -0.0905807389197569,
          -0.012838996061055902
        ],
        [
          0.357646772480324,
          0.4763884667035748
        ],
        [
          -0.5766428067733946,
          0.20681432551707482
        ],
        [
          0.10536944695680871,
          0.5390533617332681
        ],
        [
          -1.3624846173318603,
          0.367441809288761
        ],
        [
          -0.737707184323893,
          -1.6788884120957723
        ],
        [
          1.8067802964582516,
          -0.5400180860369241
        ],
        [
          -0.12574283987288493,
          1.4090445609225442
        ],
        [
          -0.7249415216273314,
          -0.530577880732009
        ],
        [
          0.5979870603647961,
          -0.16764219521902815
        ],
        [
          -0.2242066355537287,
          0.43918374515368874
        ],
        [
          -0.13017926548497277,
          -0.3721297471292508
        ],
        [
          0.27948557496849974,
          0.1180458275993911
        ],
        [
          -0.2119365015133368,
          0.10334958621494077
        ],
        [
          0.053816706039556635,
          -0.18039962303954415
        ],
        [
          0.07226266342187844,
          0.130275551785412
        ],
        [
          -0.1115646950476549,
          -0.03006602593294376
        ],
        [
          0.07674736144719566,
          -0.04749488228163233
        ],
        [
          -0.014921536698904723,
          0.07021290533563636
        ],
        [
          -0.030963313858778967,
          -0.04759289661232406
        ],
        [
          0.043239677934412864,
          0.009106531273636071
        ],
        [
          -0.028623930913827547,
          0.019209649131682976
        ],
        [
          0.005034221241637208,
          -0.026807332217999174
        ],
        [
          0.012036194469348171,
          0.017877118223665712
        ],
        [
          -0.016469678960903268,
          -0.0033710727746339023
        ],
        [
          0.010931783881471238,
          -0.007231560101740362
        ],
        [
          -0.0020642929377392145,
          0.010128027330974164
        ],
        [
          -0.004415494041174923,
          -0.006863460970480998
        ],
        [
          0.0062103056324319065,
          0.0014528677513115475
        ],
        [
          -0.0042451532650605054,
          0.00258931236733456
        ],
        [
          0.0009459031528603048,
          -0.0037965454615621562
        ],
        [
          0.0015472282068580423,
          0.0026726269879403628
        ],
        [
          -0.0023224412342954023,
          -0.0006721067510946931
        ],
        [
          0.001664509129294539,
          -0.0008860961633078337
        ],
        [
          -0.00044852396978729896,
          0.0014119325972920267
        ],
        [
          -0.0005176406297756153,
          -0.0010482448971398724
        ],
        [
          0.0008608510350609158,
          0.00031555495271415334
        ],
        [
          -0.0006550420036647528,
          0.0002881151628143557
        ],
        [
          0.00021161758424239583,
          -0.0005201981515119807
        ],
        [
          0.00016353103151961137,
          0.00041182723372634316
        ],
        [
          -0.0003157277504211726,
          -0.0001465500165353166
        ],
        [
          0.00025752977628694666,
          -8.735876332464168e-05
        ],
        [
          -9.791582925301895e-05,
          0.00018944261584037458
        ],
        [
          -4.743643741603622e-05,
          -0.00016139298265697259
        ],
        [
          0.00011429390528575508,
          6.67247177579149e-05
        ],
        [
          -0.00010079758830280773,
          2.3587605357705488e-05
        ],
        [
          4.4272467057341735e-05,
          -6.799381542791136e-05
        ],
        [
          1.1745008138658135e-05,
          6.289479869669034e-05
        ],
        [
          -4.070499314399425e-05,
          -2.972768553413452e-05
        ],
        [
          3.917307336528728e-05,
          -4.916586972402972e-06
        ],
        [
          -1.956884507289261e-05,
          2.3959991267630332e-05
        ],
        [
          -1.8498476760834418e-06,
          -2.431369852364734e-05
        ],
        [
          1.4200166617704235e-05,
          1.2968659741534045e-05
        ],
        [
          -1.5083885301699577e-05,
          2.030954464711153e-07
        ],
        [
          8.468740435292224e-06,
          -8.246166800181896e-06
        ],
        [
          -3.6177790609598474e-07,
          9.30482295767837e-06
        ],
        [
          -4.822391447467822e-06,
          -5.54721579265397e-06
        ],
        [
          5.743860487481631e-06,
          5.947756019622126e-07
        ],
        [
          -3.5942415333968362e-06,
          2.7503908741719436e-06
        ],
        [
          5.632859704747084e-07,
          -3.5184674549957535e-06
        ],
        [
          1.5790490007012958e-06,
          2.329560739071527e-06
        ],
        [
          -2.1589128440758855e-06,
          -4.922934056108443e-07
        ],
        [
          1.497995732049317e-06,
          -8.779008073461626e-07
        ],
        [
          -3.812532023113704e-07,
          1.3118549946809263e-06
        ],
        [
          -4.905216855889789e-07,
          -9.613764358412917e-07
        ],
        [
          7.992288784189536e-07,
          2.905985950688797e-07
        ],
        [
          -6.135296125892291e-07,
          2.620943454526756e-07
        ],
        [
          2.0907560322977627e-07,
          -4.809709447092712e-07
        ],
        [
          1.402254759405638e-07,
          3.898302632008326e-07
        ],
        [
          -2.906039834375059e-07,
          -1.495955294162772e-07
        ],
        [
          2.4670195421066186e-07,
          -6.970387753315268e-08
        ],
        [
          -1.0304911222862538e-07,
          1.725650856812447e-07
        ],
        [
          -3.4575803621763084e-08,
          -1.5477073500888434e-07
        ],
        [
          1.0332636759260796e-07,
          7.074710935085472e-08
        ],
        [
          -9.679244438115939e-08,
          1.4419350511818913e-08
        ],
        [
          4.6777154130485034e-08,
          -5.989393387697016e-08
        ],
        [
          6.204011901641348e-09,
          5.9341680845893423e-08
        ],
        [
          -3.55777575588328e-08,
          -3.087378367893444e-08
        ],
        [
          3.629042877222579e-08,
          -9.556904272875986e-10
        ],
        [
          -1.919162772653561e-08,
          1.950741440129049e-08
        ],
        [
          -2.8450822020016046e-10,
          -2.1150615759693572e-08
        ],
        [
          1.1543443569954681e-08,
          1.200873666252981e-08
        ],
        [
          -1.2335748751225922e-08,
          -1.0635045220869843e-09
        ],
        [
          6.673027503707171e-09,
          -5.532499500802407e-09
        ],
        [
          -2.4882871023816794e-10,
          6.449368673590961e-09
        ],
        [
          -3.2785810866368447e-09,
          -3.8394987718247905e-09
        ],
        [
          3.41930519571708e-09,
          6.894736236509876e-10
        ],
        [
          -1.7465787888283826e-09,
          1.1509895488780662e-09
        ],
        [
          7.681610974854113e-11,
          -1.4363196612317716e-09
        ],
        [
          6.889010387930076e-10,
          8.724623134808489e-10
        ],
        [
          -6.390310634883072e-10,
          -2.348832826891073e-10
        ],
        [
          2.8380421830710547e-10,
          -1.0587305189544278e-10
        ],
        [
          -1.3810527303118682e-11,
          1.65160230854996e-10
        ],
        [
          -7.30166875459549e-11,
          -1.034693545036179e-10
        ],
        [
          5.451062188889725e-11,
          4.000889002076157e-11
        ],
        [
          -2.0104067690451023e-11,
          -9.394511174238359e-12
        ],
        [
          3.4337489741422e-12,
          1.033373051922915e-12
        ]
      ]
    },
    "minus": {
      "coeffs": [
        [
          0.03523589232729328,
          -0.02580729831465122
        ],
        [
          0.05368472082309479,
          0.5538828732915198
        ],
        [
          -0.22452021048177548,
          0.011969078574721365
        ],
        [
          -0.08466367368156712,
          0.9438296779726213
        ],
        [
          -1.7084923059186379,
          -0.07345095401111479
        ],
        [
          -0.028815538385852622,
          -1.7811271964897748
        ],
        [
          1.4272032970390516,
          -0.018761957496111755
        ],
        [
          0.0001460573017751484,
          0.8752001534238601
        ],
        [
          -0.3226735133540002,
          0.10653043582202579
        ],
        [
          -0.17589678304150758,
          0.13347743444247795
        ],
        [
          -0.3760308333163782,
          -0.026942562866666322
        ],
        [
          -0.21390973051589607,
          -0.272143050595013
        ],
        [
          -0.046157654610902085,
          -0.26501998371689206
        ],
        [
          0.07376457940454441,
          -0.2521174830125867
        ],
        [
          0.1921889357798936,
          -0.15063750088520017
        ],
        [
          0.20735935474982384,
          -0.020367579116486338
        ],
        [
          0.17354312406698238,
          0.07280765651136958
        ],
        [
          0.10544498837838909,
          0.13734652982502116
        ],
        [
          0.022478170426058142,
          0.1495072114831621
        ],
        [
          -0.04183983213590809,
          0.12317028235432739
        ],
        [
          -0.08187297485665818,
          0.07634884280684251
        ],
        [
          -0.09246696714184106,
          0.022669780205410467
        ],
        [
          -0.07868433432563327,
          -0.021284119671754587
        ],
        [
          -0.05133104340069103,
          -0.048890151341455856
        ],
        [
          -0.019617109359041197,
          -0.058301948388743086
        ],
        [
          0.007648496592863115,
          -0.05217112812696335
        ],
        [
          0.025667853495301058,
          -0.036529511560680475
        ],
        [
          0.033133881300354134,
          -0.017355404842325308
        ],
        [
          0.031305218392351855,
          9.648849732600086e-05
        ],
        [
          0.02331568173388262,
          0.01251943461857715
        ],
        [
          0.012645296891124497,
          0.018728509767612138
        ],
        [
          0.0023653183230352235,
          0.0191778509716581
        ],
        [
          -0.005430835866736339,
          0.015471286137405572
        ],
        [
          -0.009824219332552956,
          0.009613620758253028
        ],
        [
          -0.010880619365600051,
          0.003471283744494402
        ],
        [
          -0.009363580887639755,
          -0.0015793545740663277
        ],
        [
          -0.006352633763319081,
          -0.0048099865163798465
        ],
        [
          -0.002917611066268063,
          -0.0060896660812167994
        ],
        [
          0.00010086383110006344,
          -0.005735774279966266
        ],
        [
          0.0022026322351847006,
          -0.004310844118244847
        ],
        [
          0.0032278727030330347,
          -0.002429389202077223
        ],
        [
          0.003287861956487779,
          -0.0006153452550199935
        ],
        [
          0.0026598623797847725,
          0.0007799434055564588
        ],
        [
          0.0016788711191924705,
          0.0015975420555492175
        ],
        [
          0.0006512478900455586,
          0.0018450575485624524
        ],
        [
          -0.00019978435114278788,
          0.0016444286269551326
        ],
        [
          -0.000754628850366276,
          0.0011719272598637242
        ],
        [
          -0.0009902107462224916,
          0.0006056077239483728
        ],
        [
          -0.0009553362623161148,
          8.843051657204047e-05
        ],
        [
          -0.0007388249519808223,
          -0.0002901087480157619
        ],
        [
          -0.0004392829242231302,
          -0.0004957933047294368
        ],
        [
          -0.00014213135313914858,
          -0.000539729401241882
        ],
        [
          9.365540489640263e-05,
          -0.0004622351912304163
        ],
        [
          0.00023938264376205235,
          -0.00031577005867055127
        ],
        [
          0.0002931795554803664,
          -0.00015065250905363446
        ],
        [
          0.0002721863808379279,
          -5.59289606437337e-06
        ],
        [
          0.0002033070759502452,
          9.652705010396889e-05
        ],
        [
          0.00011483278400957352,
          0.00014839874492839027
        ],
        [
          3.0352386794132232e-05,
          0.00015498375951059523
        ],
        [
          -3.452811627309525e-05,
          0.0001287658632187604
        ],
        [
          -7.286373700422053e-05,
          8.495551803022701e-05
        ],
        [
          -8.510982197449278e-05,
          3.762108139932218e-05
        ],
        [
          -7.677037946337007e-05,
          -2.764604943438349e-06
        ],
        [
          -5.576045451943436e-05,
          -3.030809190584009e-05
        ],
        [
          -3.009640782673902e-05,
          -4.3465572913416474e-05
        ],
        [
          -6.273740688388843e-06,
          -4.401856606319092e-05
        ],
        [
          1.1555728317341919e-05,
          -3.5703309926158766e-05
        ],
        [
          2.1689078335284675e-05,
          -2.2872814710600775e-05
        ],
        [
          2.4459247603861406e-05,
          -9.447289182145982e-06
        ],
        [
          2.1544929978657656e-05,
          1.7274543367392716e-06
        ],
        [
          1.5225609414169177e-05,
          9.11191912374131e-06
        ],
        [
          7.746706769911222e-06,
          1.2375359911567493e-05
        ],
        [
          8.873740591229765e-07,
          1.2089690768641095e-05
        ],
        [
          -4.245206663513506e-06,
          9.33998953197624e-06
        ],
        [
          -7.223664890883255e-06,
          5.354724070720397e-06
        ],
        [
          -8.16995716416364e-06,
          1.2230371051378688e-06
        ],
        [
          -7.555766253925429e-06,
          -2.2718255810152385e-06
        ],
        [
          -5.995873570497322e-06,
          -4.706192817037241e-06
        ],
        [
          -4.079046707964235e-06,
          -5.98174474573523e-06
        ],
        [
          -2.2595594443483743e-06,
          -6.238363691771401e-06
        ],
        [
          -8.126145794680348e-07,
          -5.748781860298666e-06
        ],
        [
          1.5769589724572154e-07,
          -4.822401279989979e-06
        ],
        [
          6.77079094318239e-07,
          -3.7348855224744446e-06
        ],
        [
          8.467991108303854e-07,
          -2.6892288680641582e-06
        ],
        [
          7.931589758740988e-07,
          -1.805373604487874e-06
        ],
        [
          6.30885396952504e-07,
          -1.1302711408702757e-06
        ],
        [
          4.4374479253308034e-07,
          -6.586496007733964e-07
        ],
        [
          2.8030562766442177e-07,
          -3.559063805230346e-07
        ],
        [
          1.5973921189141233e-07,
          -1.7730115570412273e-07
        ],
        [
          8.195945965931407e-08,
          -8.076789327958278e-08
        ],
        [
          3.7586458475294205e-08,
          -3.3268445662784e-08
        ],
        [
          1.520912078219288e-08,
          -1.2198412426803822e-08
        ],
        [
          5.320597501987715e-09,
          -3.893391090440635e-09
        ],
        [
          1.5580572934157704e-09,
          -1.0457359291704404e-09
        ],
        [
          3.6172022379794934e-10,
          -2.2357847548774438e-10
        ],
        [
          5.995414022594846e-11,
          -3.422888034571447e-11
        ],
        [
          5.400727335253408e-12,
          -2.8579846732814113e-12
        ]
      ]
    }
  },
  {
    "case": 1,
    "beta": [
      -0.2,
      1.8,
      1.221281696707613,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      -0.1999999999999998,
      0.5565915618571977,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus_control": [
      -0.2,
      1.8,
      1.221281696707613,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8
    ],
    "minus_control": [
      -0.1999999999999998,
      0.5565915618571977,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus": {
      "coeffs": [
        [
          -0.10780860472067272,
          -0.021289757070303346
        ],
        [
          0.3920431909271646,
          0.49769149317683636
        ],
        [
          -0.6151966419566991,
          0.19639481336655415
        ],
        [
          0.07729988654102227,
          0.5020573261118781
        ],
        [
          -1.2341978568226757,
          0.3606919357396518
        ],
        [
          -0.869427177638795,
          -1.6189344472332008
        ],
        [
          1.9423743801283448,
          -0.7063146518281814
        ],
        [
          0.04109202411843065,
          1.6493106931575165
        ],
        [
          -0.9720773547488248,
          -0.4011008136262212
        ],
        [
          0.6684023811591127,
          -0.2890763912816516
        ],
        [
          -0.25252764643113307,
          0.7290181251214644
        ],
        [
          -0.45096915889989647,
          -0.41909156511720913
        ],
        [
          0.3420954629252934,
          0.004069232065922731
        ],
        [
          -0.343669790184756,
          0.27228868878467893
        ],
        [
          -0.15456788989095843,
          -0.3432361481808091
        ],
        [
          0.13264014583111497,
          0.07946081025392354
        ],
        [
          -0.2706423253457483,
          0.017802984648994706
        ],
        [
          -0.007994070598111535,
          -0.22053006143487477
        ],
        [
          0.012558695284611242,
          0.06158332572349221
        ],
        [
          -0.15797423712043487,
          -0.08519745015782672
        ],
        [
          0.03586144561194326,
          -0.11719978302199063
        ],
        [
          -0.0354694590135726,
          0.018083159982241494
        ],
        [
          -0.06812241446574227,
          -0.09983650817052019
        ],
        [
          0.03168393041949093,
          -0.05503476865961062
        ],
        [
          -0.03958734907716479,
          -0.016016480410573915
        ],
        [
          -0.016490093000375072,
          -0.07813703289569246
        ],
        [
          0.016053417676151458,
          -0.026873013426427717
        ],
        [
          -0.026044060348976765,
          -0.03137044827774484
        ],
        [
          0.004967830755016878,
          -0.05076714840025143
        ],
        [
          0.00465963771386663,
          -0.017516090471174667
        ],
        [
          -0.011117974750993713,
          -0.03213302712800723
        ],
        [
          0.009688379337693339,
          -0.030037179369965677
        ],
        [
          6.032914947891246e-05,
          -0.015114885585326594
        ],
        [
          -0.0012072750787665359,
          -0.02581059148990829
        ],
        [
          0.00795697415303005,
          -0.01760610846223945
        ],
        [
          -0.0002345407842861681,
          -0.013703889774593211
        ],
        [
          0.003314105683350528,
          -0.018106511090321346
        ],
        [
          0.005187538244664179,
          -0.011088518852918752
        ],
        [
          0.0009293667210984272,
          -0.01156611715702817
        ],
        [
          0.004326261036191466,
          -0.011795035925966904
        ],
        [
          0.00324228978502734,
          -0.007749799753780528
        ],
        [
          0.0019306514541878523,
          -0.008920627097947952
        ],
        [
          0.0037553791955769397,
          -0.007511347946803349
        ],
        [
          0.0022362032426126942,
          -0.005794888513301349
        ],
        [
          0.002295189716859822,
          -0.006386352781009837
        ],
        [
          0.00280707305773003,
          -0.004883409532870245
        ],
        [
          0.0017737287385744718,
          -0.004380871655255513
        ],
        [
          0.0021460908335371224,
          -0.004352753781238355
        ],
        [
          0.0019975084652975217,
          -0.003316305224607324
        ],
        [
          0.0015092006097127163,
          -0.0032342280354740733
        ],
        [
          0.0017559197235860952,
          -0.002903760372263839
        ],
        [
          0.0014344605443021912,
          -0.0023416099993326042
        ],
        [
          0.0012753990970767767,
          -0.0023094866992858605
        ],
        [
          0.0013328346602104939,
          -0.0019430925042232055
        ],
        [
          0.0010649329438167379,
          -0.0016835294447826328
        ],
        [
          0.0010346251975781116,
          -0.0016041243602939051
        ],
        [
          0.0009767539570731392,
          -0.0013238854738306565
        ],
        [
          0.0008121563307455067,
          -0.001208004915865514
        ],
        [
          0.0008026509215245128,
          -0.0010971039699795532
        ],
        [
          0.0007097273867476764,
          -0.0009202189358549824
        ],
        [
          0.0006234507524183838,
          -0.0008556957293543349
        ],
        [
          0.0006005196569093455,
          -0.0007479879551520674
        ],
        [
          0.0005174724900968871,
          -0.0006472258456768372
        ],
        [
          0.0004725398881406626,
          -0.0005967455716992076
        ],
        [
          0.0004373072628423969,
          -0.0005119108548480903
        ],
        [
          0.00037728973753309476,
          -0.000454842500213727
        ],
        [
          0.00034849669350868424,
          -0.00040983910560098244
        ],
        [
          0.00031064593464640976,
          -0.00035081888919990953
        ],
        [
          0.00027054835696998164,
          -0.0003149471752959276
        ],
        [
          0.000246501886914418,
          -0.00027632992939134564
        ],
        [
          0.00021305908918067235,
          -0.00023748702999164717
        ],
        [
          0.00018582442322126176,
          -0.0002113103631722501
        ],
        [
          0.00016387379157289825,
          -0.00018062192427220473
        ],
        [
          0.0001376520802293851,
          -0.00015494951980677798
        ],
        [
          0.00011814532728220473,
          -0.00013423391580337393
        ],
        [
          9.938316970354086e-05,
          -0.00011159823248658258
        ],
        [
          8.071540313725256e-05,
          -9.416091554196886e-05
        ],
        [
          6.673191726184086e-05,
          -7.816470414520486e-05
        ],
        [
          5.281017112906148e-05,
          -6.2769202746316e-05
        ],
        [
          4.0986013693745645e-05,
          -5.107271007877228e-05
        ],
        [
          3.188778520708684e-05,
          -3.998705086528312e-05
        ],
        [
          2.3360720466768913e-05,
          -3.063419593091022e-05
        ],
        [
          1.7033386340021153e-05,
          -2.3495179859035337e-05
        ],
        [
          1.2135953658442285e-05,
          -1.7037126326538012e-05
        ],
        [
          8.056625627016512e-06,
          -1.223714648385363e-05
        ],
        [
          5.39520847096634e-06,
          -8.607070470440926e-06
        ],
        [
          3.389328491077843e-06,
          -5.644580716512107e-06
        ],
        [
          1.977582619581138e-06,
          -3.7134557228344297e-06
        ],
        [
          1.1769546774260717e-06,
          -2.3038376496653575e-06
        ],
        [
          6.09683518675667e-07,
          -1.3192834297894895e-06
        ],
        [
          2.982899152242486e-07,
          -7.684153623581229e-07
        ],
        [
          1.4876770630422117e-07,
          -3.9170014133962557e-07
        ],
        [
          5.3723732133181186e-08,
          -1.8443484746036577e-07
        ],
        [
          2.0615140707957017e-08,
          -8.9591642301174e-08
        ],
        [
          7.305667010765372e-09,
          -3.089401336435421e-08
        ],
        [
          6.098083867077709e-10,
          -1.0515556836611933e-08
        ],
        [
          3.2193174538595463e-10,
          -3.6541594699161657e-09
        ]
      ]
    },
    "minus": {
      "coeffs": [
        [
          0.04032674959867924,
          -0.023412815601861085
        ],
        [
          0.039582255477574574,
          0.5500401349929281
        ],
        [
          -0.20645022962196397,
          0.00938813086663786
        ],
        [
          -0.09571076688353951,
          0.9580245749156809
        ],
        [
          -1.7158025902518412,
          -0.09267714751317978
        ],
        [
          -0.004686396480311794,
          -1.7724491356291363
        ],
        [
          1.4020355194523582,
          -0.00889041264823405
        ],
        [
          0.011172824247604489,
          0.8538568271026391
        ],
        [
          -0.3160201854258843,
          0.12421545307943328
        ],
        [
          -0.18870314454085582,
          0.13008395946086576
        ],
        [
          -0.3688976860334353,
          -0.031552960459654764
        ],
        [
          -0.21618402997653896,
          -0.2660879649378695
        ],
        [
          -0.04867257112072779,
          -0.2694659737176861
        ],
        [
          0.07651929133086122,
          -0.2518147735784489
        ],
        [
          0.19075452073153856,
          -0.15023532182375499
        ],
        [
          0.20821275748716486,
          -0.021729414629938087
        ],
        [
          0.1741976757354553,
          0.07361504485210708
        ],
        [
          0.10527021162814551,
          0.1372469033215885
        ],
        [
          0.022967419925015727,
          0.14969861106348697
        ],
        [
          -0.041968409443356045,
          0.12358955718544412
        ],
        [
          -0.08196424736128895,
          0.07638739941258782
        ],
        [
          -0.09254443122644325,
          0.022841942245216688
        ],
        [
          -0.07888950998900632,
          -0.021277301913651247
        ],
        [
          -0.051415021757428195,
          -0.04895548972620886
        ],
        [
          -0.019697314240691165,
          -0.05835957460722615
        ],
        [
          0.007619151456592614,
          -0.05227443164514897
        ],
        [
          0.025691294290409398,
          -0.03659868511116106
        ],
        [
          0.03316633642254637,
          -0.017403742721164555
        ],
        [
          0.031355589126083994,
          7.266278885514533e-05
        ],
        [
          0.023359047870149408,
          0.012525392076393013
        ],
        [
          0.012676001897905208,
          0.018746741523911113
        ],
        [
          0.0023830382272617356,
          0.01920510562410778
        ],
        [
          -0.0054286570458868515,
          0.015498006587334584
        ],
        [
          -0.009831472809726502,
          0.009633966198231248
        ],
        [
          -0.01089365767560271,
          0.0034839925276330223
        ],
        [
          -0.009378002181931201,
          -0.0015753358163694605
        ],
        [
          -0.006364737395163026,
          -0.004812464716729898
        ],
        [
          -0.002925935925308526,
          -0.0060962183522936045
        ],
        [
          9.703454407206378e-05,
          -0.005743920082180116
        ],
        [
          0.0022026528333305337,
          -0.004318336316197556
        ],
        [
          0.003230541936760092,
          -0.002434991517538135
        ],
        [
          0.003291868630865928,
          -0.0006184770258917088
        ],
        [
          0.0026639565822055575,
          0.0007791554251299545
        ],
        [
          0.0016822166951106288,
          0.0015985255858986653
        ],
        [
          0.0006533988272363815,
          0.0018470846169196342
        ],
        [
          -0.00019889662085299312,
          0.0016467666207004876
        ],
        [
          -0.0007547900772996753,
          0.0011740163103903713
        ],
        [
          -0.0009910697296084238,
          0.000607108432825021
        ],
        [
          -0.0009565058055880314,
          8.922345756450016e-05
        ],
        [
          -0.0007399764159676889,
          -0.00028996237869606393
        ],
        [
          -0.00044019290945915485,
          -0.0004961243516485146
        ],
        [
          -0.00014269253082178047,
          -0.0005403251454771434
        ],
        [
          9.344703781110058e-05,
          -0.00046289603489188373
        ],
        [
          0.00023946004400026487,
          -0.0003163454317980107
        ],
        [
          0.000293439407431874,
          -0.00015105515171205612
        ],
        [
          0.0002725208297349024,
          -5.797223308955888e-06
        ],
        [
          0.00020362667457587776,
          9.649898029758155e-05
        ],
        [
          0.00011507832581628808,
          0.0001484960302436671
        ],
        [
          3.0497367959926295e-05,
          0.00015514538185219307
        ],
        [
          -3.448242284479982e-05,
          0.0001289358263130957
        ],
        [
          -7.289713467407834e-05,
          8.509240702174955e-05
        ],
        [
          -8.519300145588447e-05,
          3.770217560567869e-05
        ],
        [
          -7.687350436751281e-05,
          -2.743788420086626e-06
        ],
        [
          -5.5859126776183574e-05,
          -3.0337250874391822e-05
        ],
        [
          -3.0174678487663272e-05,
          -4.352447462764724e-05
        ],
        [
          -6.324462151360165e-06,
          -4.408204993869734e-05
        ],
        [
          1.1532463585045091e-05,
          -3.5745578368632376e-05
        ],
        [
          2.1688504717009028e-05,
          -2.287063294640373e-05
        ],
        [
          2.4474674240784762e-05,
          -9.382049640830481e-06
        ],
        [
          2.157003269524719e-05,
          1.8686351835087185e-06
        ],
        [
          1.525589811194732e-05,
          9.335811439928655e-06
        ],
        [
          7.7800583723176e-06,
          1.2682690850843005e-05
        ],
        [
          9.237385181673083e-07,
          1.2475485727724477e-05
        ],
        [
          -4.204663135013223e-06,
          9.79408337238598e-06
        ],
        [
          -7.17763769826374e-06,
          5.862429468660817e-06
        ],
        [
          -8.117961267503643e-06,
          1.7660232568956664e-06
        ],
        [
          -7.498709995948663e-06,
          -1.7143656650339623e-06
        ],
        [
          -5.936118485461904e-06,
          -4.156042282990981e-06
        ],
        [
          -4.019981980566275e-06,
          -5.459878099927232e-06
        ],
        [
          -2.2048600173339414e-06,
          -5.763050669910494e-06
        ],
        [
          -7.654322084954304e-07,
          -5.333864983620114e-06
        ],
        [
          1.9536205533404313e-07,
          -4.4760762088426965e-06
        ],
        [
          7.046670798420925e-07,
          -3.4592546977357192e-06
        ],
        [
          8.650856177168097e-07,
          -2.4807411622993616e-06
        ],
        [
          8.038632358849709e-07,
          -1.6560526058277827e-06
        ],
        [
          6.361386919114619e-07,
          -1.0294440542074432e-06
        ],
        [
          4.4559828467906535e-07,
          -5.947854057991774e-07
        ],
        [
          2.80398649661584e-07,
          -3.181886477288652e-07
        ],
        [
          1.5916985884107312e-07,
          -1.5668301357973918e-07
        ],
        [
          8.132527505131871e-08,
          -7.043138212370912e-08
        ],
        [
          3.7121535031324086e-08,
          -2.8572020064417285e-08
        ],
        [
          1.4940897096993443e-08,
          -1.0294951479087225e-08
        ],
        [
          5.194286189650081e-09,
          -3.2203091712486786e-09
        ],
        [
          1.5098450760074826e-09,
          -8.448397442639228e-10
        ],
        [
          3.4738616696489543e-10,
          -1.7562992927467057e-10
        ],
        [
          5.693149236458086e-11,
          -2.5968741081300066e-11
        ],
        [
          5.054731920027119e-12,
          -2.071264323476794e-12
        ]
      ]
    }
  },
  {
    "case": 2,
    "beta": [
      -0.2,
      1.8,
      1.6301136189609675,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      -0.1999999999999998,
      0.5014412422277188,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus_control": [
      -0.2,
      1.8,
      1.6301136189609675,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8
    ],
    "minus_control": [
      -0.1999999999999998,
      0.5014412422277188,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      -0.2,
      1.8,
      1.8
    ],
    "plus": {
      "coeffs": [
        [
          -0.12468842368231393,
          -0.015071185353850197
        ],
        [
          0.43031735434789864,
          0.4780493084342845
        ],
        [
          -0.6447956804860605,
          0.230365125208456
        ],
        [
          0.06262466934455103,
          0.4586776490255489
        ],
        [
          -1.1496097243421348,
          0.3810276501788831
        ],
        [
          -0.9874416487026145,
          -1.5563987347989834
        ],
        [
          1.9852270126903633,
          -0.852659991019848
        ],
        [
          0.144258321544339,
          1.776521659001444
        ],
        [
          -1.161463415145907,
          -0.3815329150829685
        ],
        [
          0.7737083142798743,
          -0.46360858981698666
        ],
        [
          -0.18544294519751447,
          0.9108374523080609
        ],
        [
          -0.6318508671128223,
          -0.47396421750049395
        ],
        [
          0.49117289068176173,
          -0.10940966405722312
        ],
        [
          -0.34869333324546714,
          0.44496049783268904
        ],
        [
          -0.27391770380655933,
          -0.4493027228950863
        ],
        [
          0.27850442680974097,
          0.048663835993499
        ],
        [
          -0.33090930660248236,
          0.136833992163469
        ],
        [
          -0.053474031096139615,
          -0.33366435648816134
        ],
        [
          0.11838655530650458,
          0.09108445232940039
        ],
        [
          -0.2356405559153601,
          -0.030375457356301108
        ],
        [
          0.04519947510534927,
          -0.20347251803848732
        ],
        [
          0.019464197549428866,
          0.07166682354179146
        ],
        [
          -0.1326212297197434,
          -0.0939211195995577
        ],
        [
          0.06612701150001024,
          -0.10287491817821777
        ],
        [
          -0.02536896948334691,
          0.03326085154786961
        ],
        [
          -0.05510409532647354,
          -0.096975947394054
        ],
        [
          0.05172531502039781,
          -0.042415502548790396
        ],
        [
          -0.03433954247372869,
          0.0006189319826590593
        ],
        [
          -0.009839343863537074,
          -0.07447201172472712
        ],
        [
          0.02961905108599749,
          -0.01411870678384565
        ],
        [
          -0.026122526310822087,
          -0.01781948019336889
        ],
        [
          0.009862563027281751,
          -0.04794216320087893
        ],
        [
          0.012458288495935586,
          -0.004993465099216533
        ],
        [
          -0.013797487253788309,
          -0.02343909951797099
        ],
        [
          0.014225744207592055,
          -0.027076687877474796
        ],
        [
          0.00303058839329283,
          -0.004306327296879059
        ],
        [
          -0.003909958527202631,
          -0.02121581667731861
        ],
        [
          0.011758116689206524,
          -0.013942322728508039
        ],
        [
          -0.00041636984174313075,
          -0.005677823648578503
        ],
        [
          0.0017637860733287403,
          -0.01588769978901031
        ],
        [
          0.007674052793602282,
          -0.007031674990280351
        ],
        [
          -0.0006416920256777201,
          -0.006414563754225237
        ],
        [
          0.003911681229975107,
          -0.010488837012257796
        ],
        [
          0.004322369608342311,
          -0.003961449740626643
        ],
        [
          0.0002220084802861149,
          -0.006015284743964654
        ],
        [
          0.003950995509175369,
          -0.0063493391218924075
        ],
        [
          0.002265809782899185,
          -0.0027731716117081707
        ],
        [
          0.001033237030297385,
          -0.004881956331799238
        ],
        [
          0.003110897444297245,
          -0.0036746531369333253
        ],
        [
          0.001258034984128593,
          -0.00227709382374695
        ],
        [
          0.0014175745144397202,
          -0.003551412025372444
        ],
        [
          0.0021443695916380347,
          -0.0021510339784553832
        ],
        [
          0.00086078852452142,
          -0.0019257850508714329
        ],
        [
          0.0014112063649415947,
          -0.002382574437666185
        ],
        [
          0.001378549629339021,
          -0.0013537983654736622
        ],
        [
          0.0007242089377204894,
          -0.001557532448531947
        ],
        [
          0.0011844153992032782,
          -0.0015160430831909705
        ],
        [
          0.0008757341602750452,
          -0.0009412381636900502
        ],
        [
          0.0006520889986002012,
          -0.0011790486667364163
        ],
        [
          0.0008931851853153185,
          -0.0009439120041404854
        ],
        [
          0.0005810670504274373,
          -0.0007016844266697375
        ],
        [
          0.0005693064581390081,
          -0.0008358143027204241
        ],
        [
          0.0006303803702929644,
          -0.0005927265391111361
        ],
        [
          0.0004151912128463762,
          -0.0005297295358327782
        ],
        [
          0.00046686912592794,
          -0.0005576000594613474
        ],
        [
          0.00043047094783203743,
          -0.0003806481176773215
        ],
        [
          0.0003153472148924086,
          -0.00038460181179050085
        ],
        [
          0.00035896314847917813,
          -0.0003491963932644136
        ],
        [
          0.00029202583278221885,
          -0.000244789530176318
        ],
        [
          0.000244048106015218,
          -0.0002567275333093749
        ],
        [
          0.00025992078723108134,
          -0.00020027843124765594
        ],
        [
          0.0001988981129468827,
          -0.00014814986049904984
        ],
        [
          0.00018373462431330023,
          -0.000148789617815484
        ],
        [
          0.00017696817705154842,
          -9.784148570162935e-05
        ],
        [
          0.00013394240031789836,
          -7.581261232598135e-05
        ],
        [
          0.0001290300957413545,
          -6.69618810460568e-05
        ],
        [
          0.00011156562065820038,
          -3.2801864183747836e-05
        ],
        [
          8.55735045838351e-05,
          -2.5943150229330463e-05
        ],
        [
          8.104013964903257e-05,
          -1.5625768553126976e-05
        ],
        [
          6.300941179249509e-05,
          1.0263629324139287e-06
        ],
        [
          4.896229353559909e-05,
          7.943329242546228e-07
        ],
        [
          4.337591845328104e-05,
          7.092679474893293e-06
        ],
        [
          3.0304379187147264e-05,
          1.141990950309192e-05
        ],
        [
          2.348771463173846e-05,
          8.573299843598558e-06
        ],
        [
          1.8623274728962793e-05,
          1.0358033932120253e-05
        ],
        [
          1.1583719150260557e-05,
          9.130043284420406e-06
        ],
        [
          8.757216927493164e-06,
          6.396429813442696e-06
        ],
        [
          5.898192384568039e-06,
          5.9977066771023594e-06
        ],
        [
          3.195043028931342e-06,
          4.055559852927279e-06
        ],
        [
          2.297283795259575e-06,
          2.5672627458621875e-06
        ],
        [
          1.200037863855824e-06,
          1.9899677637729007e-06
        ],
        [
          5.42962822183913e-07,
          1.0244243408152841e-06
        ],
        [
          3.606789137439339e-07,
          5.609362895852934e-07
        ],
        [
          1.1370987225252052e-07,
          3.5038352119728346e-07
        ],
        [
          3.986963318281996e-08,
          1.1395949445388589e-07
        ],
        [
          2.351735548455354e-08,
          5.011462022974476e-08
        ],
        [
          -6.908702460036962e-10,
          2.239979268438906e-08
        ]
      ]
    },
    "minus": {
      "coeffs": [
        [
          0.043948649578440094,
          -0.021495185189112677
        ],
        [
          0.029455344098468828,
          0.5468166572992675
        ],
        [
          -0.19327794736210566,
          0.007935471154567752
        ],
        [
          -0.10400552050831775,
          0.9682017166513971
        ],
        [
          -1.7207726331599955,
          -0.10689676245644734
        ],
        [
          0.01263540510666434,
          -1.7656450389967604
        ],
        [
          1.3837452841963707,
          -0.0022318402399071255
        ],
        [
          0.01936791291619137,
          0.8387210408067074
        ],
        [
          -0.31148243163912626,
          0.136899972532177
        ],
        [
          -0.19768784736471778,
          0.12756053890908836
        ],
        [
          -0.3639462634775855,
          -0.03465917383115725
        ],
        [
          -0.21779474376862556,
          -0.26200575152524563
        ],
        [
          -0.05036171676970015,
          -0.272470033558855
        ],
        [
          0.07832477049364339,
          -0.25165501829822295
        ],
        [
          0.1898578492786046,
          -0.15001552058231896
        ],
        [
          0.2087891289022274,
          -0.022599049193561222
        ],
        [
          0.1746405120784392,
          0.07411426202715454
        ],
        [
          0.10520091920618965,
          0.1372086596956315
        ],
        [
          0.023275776194359516,
          0.14984768518392458
        ],
        [
          -0.04204298208764579,
          0.12386726815387013
        ],
        [
          -0.08202953324454725,
          0.0764383366680244
        ],
        [
          -0.09261205749199136,
          0.022954575864238474
        ],
        [
          -0.07902759114832088,
          -0.02127149619203849
        ],
        [
          -0.05148195196459114,
          -0.048999303761902376
        ],
        [
          -0.019753764460728355,
          -0.05840642147773915
        ],
        [
          0.007599471423757574,
          -0.052346311220252094
        ],
        [
          0.02570657062324376,
          -0.036649908721094235
        ],
        [
          0.03319152684767135,
          -0.017438929474720387
        ],
        [
          0.031391557015053424,
          5.630425115576238e-05
        ],
        [
          0.02339050282409402,
          0.012529207837704554
        ],
        [
          0.012698470717533819,
          0.018760424516960177
        ],
        [
          0.0023955177928306815,
          0.01922486135052029
        ],
        [
          -0.005426998769994903,
          0.015517318669809143
        ],
        [
          -0.00983685981271923,
          0.009648804954390931
        ],
        [
          -0.010903173725008373,
          0.0034930851787012473
        ],
        [
          -0.009388434708811748,
          -0.0015724378210881626
        ],
        [
          -0.006373540546761418,
          -0.0048143056436237555
        ],
        [
          -0.0029319327904212262,
          -0.006101012198568979
        ],
        [
          9.428197025746708e-05,
          -0.0057498270428801065
        ],
        [
          0.0022026898861761787,
          -0.004323778037763707
        ],
        [
          0.0032325020732824616,
          -0.0024390420041286737
        ],
        [
          0.0032947809750730373,
          -0.0006207335500898758
        ],
        [
          0.0026669297771075053,
          0.0007785964056725505
        ],
        [
          0.0016846391017865954,
          0.0015992519566360175
        ],
        [
          0.0006549509050118369,
          0.0018485610064419807
        ],
        [
          -0.00019826037206973555,
          0.0016484650227230919
        ],
        [
          -0.000754914580368281,
          0.001175530304354598
        ],
        [
          -0.0009916975366913482,
          0.0006081928209814764
        ],
        [
          -0.0009573563895281474,
          8.979379104202088e-05
        ],
        [
          -0.0007408116201439683,
          -0.00028986114624035715
        ],
        [
          -0.0004408510539020855,
          -0.0004963682552658347
        ],
        [
          -0.000143096758519062,
          -0.0005407593764301772
        ],
        [
          9.329911968447827e-05,
          -0.00046337555234105226
        ],
        [
          0.0002395192391070645,
          -0.00031676078526498875
        ],
        [
          0.00029363045855328374,
          -0.00015134307985032637
        ],
        [
          0.0002727654033856471,
          -5.939146251783566e-06
        ],
        [
          0.00020385985001865757,
          9.648701020222193e-05
        ],
        [
          0.00011525722169557707,
          0.00014857695853080733
        ],
        [
          3.060281087832437e-05,
          0.0001552746653033176
        ],
        [
          -3.444947990249206e-05,
          0.0001290722099460389
        ],
        [
          -7.292204240568376e-05,
          8.520464884307636e-05
        ],
        [
          -8.525453940107778e-05,
          3.777172458916991e-05
        ],
        [
          -7.695008227780668e-05,
          -2.723413294522671e-06
        ],
        [
          -5.593309555384348e-05,
          -3.036315715669217e-05
        ],
        [
          -3.0234482598043114e-05,
          -4.3587900045323035e-05
        ],
        [
          -6.364859396837511e-06,
          -4.4171637017382055e-05
        ],
        [
          1.151156715343929e-05,
          -3.5849753985245314e-05
        ],
        [
          2.168393962510108e-05,
          -2.2978860407779657e-05
        ],
        [
          2.448199604320946e-05,
          -9.485088138127603e-06
        ],
        [
          2.1585146160710512e-05,
          1.779079173922178e-06
        ],
        [
          1.527605232929824e-05,
          9.267561569423886e-06
        ],
        [
          7.804149856674394e-06,
          1.2643289775046768e-05
        ],
        [
          9.520262187598694e-07,
          1.2471858187655083e-05
        ],
        [
          -4.171216883179311e-06,
          9.831677135517965e-06
        ],
        [
          -7.138143003901677e-06,
          5.94406497453017e-06
        ],
        [
          -8.072255631270685e-06,
          1.890828127519501e-06
        ],
        [
          -7.4477242141899774e-06,
          -1.5515416250140288e-06
        ],
        [
          -5.881884187477296e-06,
          -3.96444926474236e-06
        ],
        [
          -3.965314326427291e-06,
          -5.25185407779674e-06
        ],
        [
          -2.1528315271781866e-06,
          -5.552344713751524e-06
        ],
        [
          -7.187971949935992e-07,
          -5.133660974261568e-06
        ],
        [
          2.3463706668150321e-07,
          -4.297167782029608e-06
        ],
        [
          7.356580035076655e-07,
          -3.3087735558373927e-06
        ],
        [
          8.879135382509818e-07,
          -2.361676952680908e-06
        ],
        [
          8.194821106229599e-07,
          -1.5675808283042478e-06
        ],
        [
          6.459975208836456e-07,
          -9.67872736971018e-07
        ],
        [
          4.5128495076825937e-07,
          -5.548043573546305e-07
        ],
        [
          2.833549051615869e-07,
          -2.9408748326904306e-07
        ],
        [
          1.6052551015124735e-07,
          -1.4328440276626976e-07
        ],
        [
          8.185347596180301e-08,
          -6.362119777097911e-08
        ],
        [
          3.728286516081056e-08,
          -2.544355348157358e-08
        ],
        [
          1.4970234903261098e-08,
          -9.016340268915097e-09
        ],
        [
          5.19037760115482e-09,
          -2.76569504773759e-09
        ],
        [
          1.5039523348391003e-09,
          -7.089107240141821e-10
        ],
        [
          3.4474485630866705e-10,
          -1.4331350797646565e-10
        ],
        [
          5.6251261047870174e-11,
          -2.048399169453303e-11
        ],
        [
          4.971233812696725e-12,
          -1.5698695996963862e-12
        ]
      ]
    }
  }
]
```


# Complete additive source RETAINED_reproduce_wall.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=512;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r

# Standalone whole-boundary verification of exact decimal-rational trial fields.
from fractions import Fraction
NJ=20;CELLS=512;RHO=I.rat(1,64)
import sys
CASE=int(sys.argv[1])
source=json.loads((out/'RETAINED_FROZEN_ENDPOINTS.json').read_text(encoding='utf-8'))[CASE]
def dec(v):
 f=Fraction(str(v));return I.rat(f.numerator,f.denominator)
def crabs(c):return c.r.abs()+c.i.abs()
def jzero():return [C() for _ in range(NJ+1)]
def jc(c):r=jzero();r[0]=cc(c);return r
def ja(a,b):return [x+y for x,y in zip(a,b)]
def js(a,c):return [x*c for x in a]
def jm(a,b):return [sum((a[j]*b[n-j] for j in range(n+1)),C()) for n in range(NJ+1)]
def ji(a):
 b=jzero();b[0]=C(1)/a[0]
 for n in range(1,NJ+1):b[n]=-sum((a[j]*b[n-j] for j in range(1,n+1)),C())/a[0]
 return b
def exp_ireal(q):
 term=C(1);s=C(1)
 for m in range(1,121):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # |q|<10 at every real center; absolute tail <=3^10*10^121/121!
 tail=I.rat(3**10*10**121,math.factorial(121))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def je(a):
 if a[0].r.l!=0 or a[0].r.h!=0:raise ValueError('exponent constant is not pure imaginary')
 b=jzero();b[0]=exp_ireal(a[0].i)
 for n in range(1,NJ+1):b[n]=sum((a[j]*j*b[n-j] for j in range(1,n+1)),C()).scale(I.rat(1,n))
 return b
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw
def radial_jet(pw,x0):
 return [C(sum((pw[m]*math.comb(m,j)*power(x0,m-j) for m in range(j,9)),I())) if j<=8 else C() for j in range(NJ+1)]
def power(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def cauchy_bound(co,h):
 # Every radius graph in beta box[-.2,1.8] has |r(z)|>28/5 on the rho tube.
 # |exp(ir)|,|exp(ir z)|<2 and |P_n(z)|<=(5/4)^n there.
 K=I(2)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K
records=[]
for side in ['plus','minus']:
 row=source;beta=[dec(v) for v in row[side+'_control']];co=[C(dec(z[0]),dec(z[1])) for z in row[side]['coeffs']];M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 K=cauchy_bound(co,hc);ratio=I.rat(64,CELLS)
 rem=K*power(ratio,NJ+1)/(1-ratio)
 # Sum_(m>NJ) m ratio^(m-1) =ratio^NJ[(NJ+1)-NJ ratio]/(1-ratio)^2
 drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
 maxv=0;maxd=0;largest_cell=None;q2sum=I();g2sum=I()
 for cell in range(CELLS):
  x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
  rj=radial_jet(pw,x0);invr=ji(rj);eir=je(js(rj,C(0,1)))
  p=je(js(jm(rj,xj),C(0,1)))
  R0=js(jm(eir,invr),C(0,-1)/hc[0]);R1=js(jm(eir,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1)/hc[1])
  P0=jc(1);P1=xj
  val=ja(p,ja(js(R0,co[0]),js(jm(R1,P1),co[1])))
  for n in range(1,M):
   R2=ja(js(jm(invr,R1),(2*n+1)*hc[n]/hc[n+1]),js(R0,-hc[n-1]/hc[n+1]))
   P2=js(ja(js(jm(xj,P1),2*n+1),js(P0,-n)),I.rat(1,n+1))
   val=ja(val,js(jm(R2,P2),co[n+1]));R0,R1=R1,R2;P0,P1=P1,P2
  delta=I.rat(1,CELLS)
  vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
  db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
  q2sum=q2sum+I.rat(256*22,7)*2*delta*vb.sq()
  g2sum=g2sum+I.rat(2*22,7)*2*delta*(1-x0.sq()-delta.sq()/3)*db.sq()
  if vb.h>maxv:maxv=vb.h;largest_cell=cell
  maxd=max(maxd,db.h)
 records.append({'side':side,'M':M,'K':K.record(),'tail_value':rem.record(),'tail_derivative':drem.record(),'sup_value_upper':I(0,maxv,True).record(),'sup_dmu_upper':I(0,maxd,True).record(),'largest_cell':largest_cell,'whole_wall_L2_upper':q2sum.sqrt().record(),'whole_wall_gradient_L2_upper':g2sum.sqrt().record()})
 print(json.dumps(records[-1]),flush=True)
result={'scope':'Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder','dyadic_bits':P,'cells':CELLS,'jet_order':NJ,'rho':'1/64','source':'RETAINED_FROZEN_ENDPOINTS.json','case':CASE,'records':records}
(out/f'RETAINED_TRACE_{CASE:02d}.json').write_text(json.dumps(result,indent=2),encoding='utf-8')

```


# Complete additive source RETAINED_reproduce_norms.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=256;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw

from fractions import Fraction
N=96
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def dec(v):
 q=Fraction(str(v));return I.rat(q.numerator,q.denominator)
ha=hconstants(N)
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
etail=I.rat(81*4**101,math.factorial(101));mom=[]
for r in range(2*N+1):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
 mom.append(C(v.r.enlarge(2*etail),v.i.enlarge(2*etail)))
def osc(poly):return sum((v*mom[n] for n,v in enumerate(poly)),C())
def ataninv(q):
 r=I(0)
 for n in range(160):r=r+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return r.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)
def normpair(fp,fm):
 a=integ(pmul(fp,[v.conj() for v in fp])).r+integ(pmul(fm,[v.conj() for v in fm])).r
 cross=(e4*osc(pmul(fp,[v.conj() for v in fm]))).r
 return (2*pi*(a-2*cross)).sqrt()
def trialpoly(data):
 co=[C(dec(z[0]),dec(z[1]))*cip(-(n+1))/ha[n] for n,z in enumerate(data['coeffs'])]
 return pcomb(Ps,co)

source=json.loads((out/'RETAINED_FROZEN_ENDPOINTS.json').read_text(encoding='utf-8'))
records=[]
for data in source:
 fp=trialpoly(data['plus']);fm=trialpoly(data['minus']);nn=normpair(fp,fm)
 fn=4*pi*nn
 records.append({'case':data['case'],'trial_FF1_norm':nn.record(),'trial_f_norm':fn.record()})
 print(json.dumps(records[-1]),flush=True)
rec={'scope':'EXACT outward all-angle norms of decimal-rational entire outgoing trial fields; physical response discrepancy separate','records':records}
(out/'RETAINED_ALL_ANGLE_NORMS.json').write_text(json.dumps(rec,indent=2))

```


# Complete additive source RETAINED_reproduce_aggregate.py

```python
"""Refined continuous q/G metric + complete angular intervals, exact rationals."""
import json
from fractions import Fraction
from pathlib import Path
out=Path(__file__).resolve().parent
def bd(v):
 d=1<<v['denominator_power_two'];return Fraction(int(v['lo_num']),d),Fraction(int(v['hi_num']),d)
def rec(q):return {'numerator':str(q.numerator),'denominator':str(q.denominator),'display':float(q)}
norms=json.loads((out/'RETAINED_ALL_ANGLE_NORMS.json').read_text())['records'];rows=[]
for rr in norms:
 case=rr['case'];tr=json.loads((out/f'RETAINED_TRACE_{case:02d}.json').read_text());err=Fraction(0);sides=[]
 for sr in tr['records']:
  q=bd(sr['whole_wall_L2_upper'])[1];G=bd(sr['whole_wall_gradient_L2_upper'])[1]
  # sqrt(4pi A)*8 <8*sqrt(2048)*pi <8448/7 when A<512pi.
  ee=Fraction(8448,7)*(G+q);err+=ee
  sides.append({'side':sr['side'],'q_upper':rec(q),'G_upper':rec(G),'q_normal_error_upper':rec(8*G+7*q),'radial_derivative_error_L2_upper':rec(9*G+7*q),'f_error_upper':rec(ee)})
 lo,hi=bd(rr['trial_f_norm'])
 rows.append({'case':case,'physical_f_lower':rec(lo-err),'physical_f_upper':rec(hi+err),'sum_f_error_upper':rec(err),'side_bounds':sides})
def f(r,k):return Fraction(int(r[k]['numerator']),int(r[k]['denominator']))
decreases=[f(a,'physical_f_lower')-f(b,'physical_f_upper') for a,b in zip(rows,rows[1:])]
decrease=min(decreases)
obj={'scope':'Same exact physical escape geometries; refined L96 full continuous original-plane bound, all physical f norms /k','records':rows,'strict_actual_decrease':decrease>0,'absolute_decrease_lower':rec(decrease),'successive_decreases':[rec(q) for q in decreases]}
(out/'RETAINED_PHYSICAL_NORMS.json').write_text(json.dumps(obj,indent=2))
print(json.dumps(obj,indent=2))
if decrease<=0:raise SystemExit(2)

```


# Actual wall output TRACE_REFINED_P512_00.json (retained local case0)

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 512,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "REFINED_CERT_INPUTS.json",
  "case": 0,
  "records": [
    {
      "side": "plus",
      "M": 96,
      "K": {
        "lo_num": "80323484063145341688915473514375557641102283146840821280195699178103822664561663627033122253072763070338966358462807482791722564875696721115627128850537264918694",
        "hi_num": "80323484063145341688915473514375557641102283764586726876191553278695689592459280993173403788678913745561873221788871542353446632546302396509150170440963683231213",
        "denominator_power_two": 512,
        "display_lo": 5990799.128600676,
        "display_hi": 5990799.128600676
      },
      "tail_value": {
        "lo_num": "9952788105470511117530095887658345446485309842085182848115302139623369715954507092622415883790609136621681841770524029758831774987906749176563",
        "hi_num": "9952788105470511117530095887658345446485309918629348892824334799699043503708194612818654400928071078861067584720295906003167187479212637272468",
        "denominator_power_two": 512,
        "display_lo": 7.423128491603566e-13,
        "display_hi": 7.423128491603566e-13
      },
      "tail_derivative": {
        "lo_num": "107740353068590492920280077997599826364695834084835259356969304990300066228024104207222312287159599705234937606000461268429319511640517403657612323",
        "hi_num": "107740353068590492920280077997599826364695834913436791671808113397427817219570307854420907983532216295968036757109306081899428114060688114565493716",
        "denominator_power_two": 512,
        "display_lo": 8.035642636853596e-09,
        "display_hi": 8.035642636853596e-09
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "379559526031061130031382847773553619853309225732392951126292349502330949094279757605698075630331350123285053010045193394375047133293610480206521",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 2.8308842729125082e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "864017937883281602555613805744415535721846716987809176767468544481024697201268244358370768166048068548920070144788176073390232702815117725479852790",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 6.44414017860249e-08
      },
      "largest_cell": 0,
      "whole_wall_L2_upper": {
        "lo_num": "856797465979743437911627545410168179186975890917495311255370380551781237315443470899974915497169269360626382175380737510060927504341179632936050",
        "hi_num": "856797465979743437911627545410168179186975892839517638408808983806754258411067704964572553858630322794428276900507757596788765622502933595026715",
        "denominator_power_two": 512,
        "display_lo": 6.390287438905844e-11,
        "display_hi": 6.390287438905844e-11
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "312717223947715570957193897558546802218967751517550000206677818302786344429406215479564132868026739567466169486011374693426420791917334031087786317",
        "hi_num": "312717223947715570957193897558546802218967753915637322084542476020146017475976136568419004080326675495859240298573484371926875185736400251500353128",
        "denominator_power_two": 512,
        "display_lo": 2.3323516087171038e-08,
        "display_hi": 2.3323516087171038e-08
      }
    },
    {
      "side": "minus",
      "M": 96,
      "K": {
        "lo_num": "10424263794555904876961034330447370352420507247505036997753567003048161919577636525152802209105064488537999460714051993341066920106009607802984967022304493888298147",
        "hi_num": "10424263794555904876961034330447370352420507248122782903349310230350433889922008345896218394835628799132177848522816199224795384938640566570792292534833182461991465",
        "denominator_power_two": 512,
        "display_lo": 777477112.5171193,
        "display_hi": 777477112.5171193
      },
      "tail_value": {
        "lo_num": "1291658223156514301319633488155540504468334464465993464687179094852128183668065282660937981433028165765959384403868779925305998668608584727086619",
        "hi_num": "1291658223156514301319633488155540504468334464542537630731856824823796258683543831388524706355100787387171203971098761310170571688024713489614642",
        "denominator_power_two": 512,
        "display_lo": 9.633627136557917e-11,
        "display_hi": 9.633627136557917e-11
      },
      "tail_derivative": {
        "lo_num": "13982384788272575385256649599782033895227501768482160111447954727359266463661616408416462354438448898440191187512508666802855336444640588039959385936",
        "hi_num": "13982384788272575385256649599782033895227501769310761643762454679692569328286316766756692592680588180721469307444854248148497891461680098484148435127",
        "denominator_power_two": 512,
        "display_lo": 1.0428538998568752e-06,
        "display_hi": 1.0428538998568752e-06
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1293353865074080159483577206897173123825940217863911473140453974975100761047943861332348581030968694525505458762680439962503824934710781047937624",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.646273811737229e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13984960564979785153385912744395860864413490218997038759190951387842025310008850046716330182130288131280954832429266309455115609564988799591817245467",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.043046010060174e-06
      },
      "largest_cell": 511,
      "whole_wall_L2_upper": {
        "lo_num": "51815745249660809215252675117096619628252898046512741243796709445345127235187078075440808942754082952686989604052402644040447612921664703131431946",
        "hi_num": "51815745249660809215252675117096619628252898049583243318249169087176578296899177316951489575102456265307457009909660486490694377261378594046522762",
        "denominator_power_two": 512,
        "display_lo": 3.8645948331303885e-09,
        "display_hi": 3.8645948331303885e-09
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "40478836639020835055146126593184145436865337164966257394140866381291493183229973726877251678364216798330284518910021094437094698617946586848655140915",
        "hi_num": "40478836639020835055146126593184145436865337167365048437723337693491495407046502315577855631065319454613735182610751623450491219071138650357952650825",
        "denominator_power_two": 512,
        "display_lo": 3.0190495605640837e-06,
        "display_hi": 3.0190495605640837e-06
      }
    }
  ]
}
```


# Actual wall output TRACE_LARGER_P512_01.json (retained local case1)

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 512,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "LARGER_CERT_INPUTS.json",
  "case": 1,
  "records": [
    {
      "side": "plus",
      "M": 96,
      "K": {
        "lo_num": "120536905361325296608615236080391513850570378105658497166932400785868475477793194938431026401262845164246602131828653614820748885088188973319606276366714639163259060",
        "hi_num": "120536905361325296608615236080391513850570378106276243072528144013392986838302783358068809483453782887423648971071964965404316675825035727800887841962636831378206758",
        "denominator_power_two": 512,
        "display_lo": 8990053108.69197,
        "display_hi": 8990053108.69197
      },
      "tail_value": {
        "lo_num": "14935585675134689530978858747844351149109347592920969629200558901014933798706711258379639166396358875933507701558095138660648663922096921380527488",
        "hi_num": "14935585675134689530978858747844351149109347592997513795245236631014139294251216262502431645028283981372150230361644697515906063467204192022887930",
        "denominator_power_two": 512,
        "display_lo": 1.1139468698518739e-09,
        "display_hi": 1.1139468698518739e-09
      },
      "tail_derivative": {
        "lo_num": "161679848588429461985636285782379078953558560457311342088900221611901089075828536044996505353264355740391068513323745318164187593908688044932978714677",
        "hi_num": "161679848588429461985636285782379078953558560458139943621214721564532488451597166215340608619094749567493722265126284085566471123612980693532336521075",
        "denominator_power_two": 512,
        "display_lo": 1.2058634001413657e-05,
        "display_hi": 1.2058634001413657e-05
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "17102564036907596452742262881067896636591621471938439277621969210445109575505307349865030388715724837690544475533013617352591021591228284184485789",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.2755674996442776e-09
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "166581295521659856475047412113902327707449076292737885909314710081227329478431864251803150700037943792616440715668913033626706854100806947669958914340",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.2424200614452944e-05
      },
      "largest_cell": 0,
      "whole_wall_L2_upper": {
        "lo_num": "599799452268272066173382569716403668606803996060701748473059012474251182437411033620227338869269630168251287938244306238396423491484007630724942114",
        "hi_num": "599799452268272066173382569716403668606803996063772186177144011775946996154385758997967700955016052631394845174274900194551422999565194459692457870",
        "denominator_power_two": 512,
        "display_lo": 4.4735086854040276e-08,
        "display_hi": 4.4735086854040276e-08
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "468064430754398657958044384564427798594809040210710673992912522788333942934220986437873949871221579921128705079476713822126085420352677585113835106373",
        "hi_num": "468064430754398657958044384564427798594809040213109465023605740122774162484567136554593551152708100048444552969222588064192706224148470149107764085005",
        "denominator_power_two": 512,
        "display_lo": 3.49098400872157e-05,
        "display_hi": 3.49098400872157e-05
      }
    },
    {
      "side": "minus",
      "M": 96,
      "K": {
        "lo_num": "9958119153436403703700892528307930546451512109572310478347731744118616170263024737358421301066200641165403906179256761016390655163185070643926830228587355990463326",
        "hi_num": "9958119153436403703700892528307930546451512110190056383943474971420668389158858451105253007446565169945320856079816854172762942506987722524122171448302068755246678",
        "denominator_power_two": 512,
        "display_lo": 742710456.8821965,
        "display_hi": 742710456.8821965
      },
      "tail_value": {
        "lo_num": "1233898790860029847175916380774919927312469270841967050792151636551687042822688905765026756942461052045255463854466429027525643896875290568044164",
        "hi_num": "1233898790860029847175916380774919927312469270918511216836829366523327888695548957105972327507782727905083801762721172000563591483918024211958485",
        "denominator_power_two": 512,
        "display_lo": 9.202837610050046e-11,
        "display_hi": 9.202837610050046e-11
      },
      "tail_derivative": {
        "lo_num": "13357130682315660242800319952800047487432810209617270748689440344477233908133153503321523933438846954254468289862292589427111884561374574012016374595",
        "hi_num": "13357130682315660242800319952800047487432810210445872281003940296810242013399131110523165584175677712819375737481708504216386672612196028955052298960",
        "denominator_power_two": 512,
        "display_lo": 9.96220318198789e-07,
        "display_hi": 9.96220318198789e-07
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1235359577190567778599205606931002698879008004185732242274808160935424146320210270025953757962034570520105322042361370526194023567993121281394548",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.213732652238677e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13359107908304486456838899158239571068767606077864872758850366245566393858813920680509302740909705785878128123878649344763378779370874724859041699729",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.963677864500616e-07
      },
      "largest_cell": 511,
      "whole_wall_L2_upper": {
        "lo_num": "49498671021274269127611515232647952845158643738172699564043458403041286333510202715880502094103582659669926571633015997626536732570046243445199904",
        "hi_num": "49498671021274269127611515232647952845158643741243201641723078329263339704813399159820892040881336032887352507604407289635239669093890645147261184",
        "denominator_power_two": 512,
        "display_lo": 3.6917795421824923e-09,
        "display_hi": 3.6917795421824923e-09
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "38668734082155996193920154508063716208848616386718765637573511312970714651888586802506958120155126610577112836903166990704696505444947700167105573411",
        "hi_num": "38668734082155996193920154508063716208848616389117556681156265745875723999715703969547265496683695631950421726754518564624264453359953131883337218932",
        "denominator_power_two": 512,
        "display_lo": 2.884045944288937e-06,
        "display_hi": 2.884045944288937e-06
      }
    }
  ]
}
```


# Actual wall output TRACE_POST_P512_01.json (retained local case2)

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 512,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "POST_CERT_INPUTS.json",
  "case": 1,
  "records": [
    {
      "side": "plus",
      "M": 96,
      "K": {
        "lo_num": "145238667916670991448708418400569799580693284972691217197867198147071820969985118629036794976805905890684748947884232598710604065130051176223994185804144598898869560",
        "hi_num": "145238667916670991448708418400569799580693284973308963103463201778053680760280040273901215828337213720126861314944287762540299233553878996082826705423607457960383685",
        "denominator_power_two": 512,
        "display_lo": 10832394726.681679,
        "display_hi": 10832394726.681679
      },
      "tail_value": {
        "lo_num": "17996351918189190994395752864309154782547951777786436164925653927948423514950386146637223598500480631678529918462494142768031361809322581911990762",
        "hi_num": "17996351918189190994395752864309154782547951777862980330970363924232678142376859300452966508332173575211370523325434158744806440092727223388246757",
        "denominator_power_two": 512,
        "display_lo": 1.3422292452444342e-09,
        "display_hi": 1.3422292452444342e-09
      },
      "tail_derivative": {
        "lo_num": "194813080421814876684476081292270073257479084844792140976200907434888534324125780092511750771424631478010326157344850880341477781780461138137573152244",
        "hi_num": "194813080421814876684476081292270073257479084845620742508515756674665059845249841478731998590768397833602401825072585544720921829209499725638255167260",
        "denominator_power_two": 512,
        "display_lo": 1.4529823326806035e-05,
        "display_hi": 1.4529823326806035e-05
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "26345080383985252013388580580206933366892189767092830170769268088952401556721275857191230516394461504667984880910751419129501274175218912043930847",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.964905860946208e-09
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "213866197382939483632814997985711752196898318979887365274237995640736428296442406712284354506378356967211858414189082690614185942025239591340680987846",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.5950869709680807e-05
      },
      "largest_cell": 0,
      "whole_wall_L2_upper": {
        "lo_num": "725170845645266560873433639020163290584276696375080079669679033718195853513471034792375493246158262084907032448468629136875545268155829574870763627",
        "hi_num": "725170845645266560873433639020163290584276696378149934617940575425405965710295511652156011003295751941698161925481757691508884608531187330114632803",
        "denominator_power_two": 512,
        "display_lo": 5.40857125515499e-08,
        "display_hi": 5.40857125515499e-08
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "563999765644486355692029750125464775502291363887180236454685115794770067663923380944689916013262430433090385724193131343167930330154347505634224834557",
        "hi_num": "563999765644486355692029750125464775502291363889579027364103745974323163723646196440715303627791496851678623132133257056345761071325844404497546814539",
        "denominator_power_two": 512,
        "display_lo": 4.206502424493643e-05,
        "display_hi": 4.206502424493643e-05
      }
    },
    {
      "side": "minus",
      "M": 96,
      "K": {
        "lo_num": "9709202248319723423687957573809995488819177427947184713957917581463529942138172521161400288362094819620588138681455068899157675227582846181005113627194214850728791",
        "hi_num": "9709202248319723423687957573809995488819177428564930619853678632906303421980105203205176911450140364659949627749553151430532455587519537476748387483715673811428142",
        "denominator_power_two": 512,
        "display_lo": 724145385.9610362,
        "display_hi": 724145385.9610362
      },
      "tail_value": {
        "lo_num": "1203055790940501511844127471381203281598966161854145411301295162350601746114430858610470559444852032561475268805434583302807393223844756088277893",
        "hi_num": "1203055790940501511844127471381203281598966161930689577383147746804270478691968356991720460361558421761230882239242972156120936735907614628455407",
        "denominator_power_two": 512,
        "display_lo": 8.972800007477823e-11,
        "display_hi": 8.972800007477823e-11
      },
      "tail_derivative": {
        "lo_num": "13023250802043920365928657610197437123777608554379960383823848888897028273366730391723859587499015374196907138428658712050504718418580033906477956655",
        "hi_num": "13023250802043920365928657610197437123777608555208561916540771951691485684766084888486372800622492995339861618937267922586031443157162200869405272230",
        "denominator_power_two": 512,
        "display_lo": 9.713184190951992e-07,
        "display_hi": 9.713184190951992e-07
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1204685393852050233288581485852260318476719979382407171762702778485842034168524266280539671634733547525514980379107143070363960381822091712049222",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 8.98495414124871e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13026017362519567006549938405107015385997290955775135967032560265358878091978042467868787459183219917743117766857983958420363465048524068227887758441",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.715247586020077e-07
      },
      "largest_cell": 511,
      "whole_wall_L2_upper": {
        "lo_num": "48261486919644987192831547459975417880093530795720015665454505085870562220846683460819392900443161509381595952247413738091059024712789230438943025",
        "hi_num": "48261486919644987192831547459975417880093530798790517740721920119217732435360660028428134018112089389204089102539289764590169264956967615780613721",
        "denominator_power_two": 512,
        "display_lo": 3.599506136410742e-09,
        "display_hi": 3.599506136410742e-09
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "37702156913243399028588624125081392544639780391901841143328792257848757013916011209733142836405353284248933998612714273615776456526738488935679618799",
        "hi_num": "37702156913243399028588624125081392544639780394300632188076143401718272047668627424346459922904053429166164497430849504449708791404367721899821849249",
        "denominator_power_two": 512,
        "display_lo": 2.811955325601447e-06,
        "display_hi": 2.811955325601447e-06
      }
    }
  ]
}
```


# Actual exact output ALL_ANGLE_NORMS_LARGER.json

```json
{
  "scope": "EXACT outward all-angle norms of decimal-rational entire outgoing trial fields; physical response discrepancy separate",
  "records": [
    {
      "case": 0,
      "trial_FF1_norm": {
        "lo_num": "1672777992949493940221491466020992363568245572337541917835179966324940287702714",
        "hi_num": "1672777992949493940221491466020992363568256649071967082905295416754145505426565",
        "denominator_power_two": 256,
        "display_lo": 14.446392702364417,
        "display_hi": 14.446392702364417
      },
      "trial_f_norm": {
        "lo_num": "21020748214947236449434326615808043761527998608693396619092163910274826481409043",
        "hi_num": "21020748214947236449434326615808043761528137803043380074074784461008645857918574",
        "denominator_power_two": 256,
        "display_lo": 181.538724738485,
        "display_hi": 181.538724738485
      }
    },
    {
      "case": 1,
      "trial_FF1_norm": {
        "lo_num": "1660602225070677845623336431988627855690406056361930283740466468528641755793537",
        "hi_num": "1660602225070677845623336431988627855690417697391441905723609026328548909081943",
        "denominator_power_two": 256,
        "display_lo": 14.341240718675255,
        "display_hi": 14.341240718675255
      },
      "trial_f_norm": {
        "lo_num": "20867743003267623558651393748783712390351548508340531060934516531770093912279593",
        "hi_num": "20867743003267623558651393748783712390351694793831706795337911124446749515532785",
        "denominator_power_two": 256,
        "display_lo": 180.21734594061195,
        "display_hi": 180.21734594061195
      }
    }
  ]
}
```


# Actual exact output ALL_ANGLE_NORMS_POST.json

```json
{
  "scope": "EXACT outward all-angle norms of decimal-rational entire outgoing trial fields; physical response discrepancy separate",
  "records": [
    {
      "case": 0,
      "trial_FF1_norm": {
        "lo_num": "1660602225070677845623336431988627855690406056361930283740466468528641755793537",
        "hi_num": "1660602225070677845623336431988627855690417697391441905723609026328548909081943",
        "denominator_power_two": 256,
        "display_lo": 14.341240718675255,
        "display_hi": 14.341240718675255
      },
      "trial_f_norm": {
        "lo_num": "20867743003267623558651393748783712390351548508340531060934516531770093912279593",
        "hi_num": "20867743003267623558651393748783712390351694793831706795337911124446749515532785",
        "denominator_power_two": 256,
        "display_lo": 180.21734594061195,
        "display_hi": 180.21734594061195
      }
    },
    {
      "case": 1,
      "trial_FF1_norm": {
        "lo_num": "1646251971207734688555470832491211901724359943790288114626843259207763168587957",
        "hi_num": "1646251971207734688555470832491211901724372209919584143334028282847118082611263",
        "denominator_power_two": 256,
        "display_lo": 14.217309507506483,
        "display_hi": 14.217309507506483
      },
      "trial_f_norm": {
        "lo_num": "20687412394815740463052922178433339314322185738575918727674852874730827064527569",
        "hi_num": "20687412394815740463052922178433339314322339879302656272989614734140177412953825",
        "denominator_power_two": 256,
        "display_lo": 178.65998041037875,
        "display_hi": 178.65998041037875
      }
    }
  ]
}
```


# Actual exact output PHYSICAL_NORM_ENCLOSURES_LARGER_P512.json

```json
{
  "scope": "Same exact physical escape geometries; refined L96 full continuous original-plane bound, all physical f norms /k",
  "records": [
    {
      "case": 0,
      "physical_f_lower": {
        "numerator": "33277166835854694242281683289208290964415503122394302297269973626227300796977289900117700388280843093228120379091638239398815188979654912032784830962662133",
        "denominator": "183309874042183944720738623022345552524131954578411628211064316613383492598661775073463125170250632800449654311143363976516166366569582010986397545005056",
        "display": 181.5350482876707
      },
      "physical_f_upper": {
        "numerator": "33278514695326081820590582253206473335983610907847861654167688855220764878993376675014829424361540530416782402168201667847020718235813163912792377367135499",
        "denominator": "183309874042183944720738623022345552524131954578411628211064316613383492598661775073463125170250632800449654311143363976516166366569582010986397545005056",
        "display": 181.5424011892993
      },
      "sum_f_error_upper": {
        "numerator": "673929735693789154449481999091185783943713789121181290592614879435113308491783513503275146505031019075511989085236232055097342027096022380262060131595",
        "denominator": "183309874042183944720738623022345552524131954578411628211064316613383492598661775073463125170250632800449654311143363976516166366569582010986397545005056",
        "display": 0.003676450814311846
      },
      "side_bounds": [
        {
          "side": "plus",
          "q_upper": {
            "numerator": "856797465979743437911627545410168179186975892839517638408808983806754258411067704964572553858630322794428276900507757596788765622502933595026715",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 6.390287438905844e-11
          },
          "G_upper": {
            "numerator": "39089652993464446369649237194818350277370969239454665260567809502518252184497017071052375510040834436982405037321685546490859398217050031437544141",
            "denominator": "1675975991242824637446753124775730765934920727574049172215445180465220503759193372100234287270862928461253982273310756356719235351493321243304206125760512",
            "display": 2.3323516087171038e-08
          },
          "q_normal_error_upper": {
            "numerator": "2507735373843582771722932573286245595006050862574975200145201471047815419616686566482104040519623816226434920326891429278592522845248722547168012029",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 1.870354488180917e-07
          },
          "radial_derivative_error_L2_upper": {
            "numerator": "2820452597791298342680126470844792397225018616490612522229743947067961437092662703050523044599950491722294160625464913650519398030985122798668365157",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 2.1035896490526274e-07
          },
          "f_error_upper": {
            "numerator": "10347942706651945375038482328430580023139106083679735710857392405130441467234777741021658028928115092015571062990641740274280910394843805108147534819",
            "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
            "display": 2.8225273626751386e-05
          }
        },
        {
          "side": "minus",
          "q_upper": {
            "numerator": "25907872624830404607626337558548309814126449024791621659124584543588289148449588658475744787551228132653728504954830243245347188630689297023261381",
            "denominator": "6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042048",
            "display": 3.8645948331303885e-09
          },
          "G_upper": {
            "numerator": "40478836639020835055146126593184145436865337167365048437723337693491495407046502315577855631065319454613735182610751623450491219071138650357952650825",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 3.0190495605640837e-06
          },
          "q_normal_error_upper": {
            "numerator": "162096701664457153052837890735646419916160233812633735102507222865771099652225156382920752737774136415383516829977690305504682306604969426510973432967",
            "denominator": "6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042048",
            "display": 2.4179448648344584e-05
          },
          "radial_derivative_error_L2_upper": {
            "numerator": "364672239967935141160821908064476985269185804792632518642737783425033694711496815081419361106613592285380768842566132234459855832281077503379899516759",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 2.7198498208908667e-05
          },
          "f_error_upper": {
            "numerator": "191073075525846623360560787979134426837755496022668977924910338066442310788047464180789804997304846151286915301068831767131486163399600136487996104053",
            "denominator": "52374249726338269920211035149241586435466272736689036631732661889538140742474792878132321477214466514414186946040961136147476104734166288853256441430016",
            "display": 0.003648225540685095
          }
        }
      ]
    },
    {
      "case": 1,
      "physical_f_lower": {
        "numerator": "66054494347902861632552750212283013222994975393682804156753109662706368665874072557597432404565297000438424612293464379114227609643045895332127620178094353",
        "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
        "display": 180.1716756749889
      },
      "physical_f_upper": {
        "numerator": "66087981590458211349784909737471404300379495796203318962147423342599288199031273711117986194646052961539937257958179346738324292431854411715951110755997423",
        "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
        "display": 180.26301620623502
      },
      "sum_f_error_upper": {
        "numerator": "16743621277674858616079762594195538692028617434987057224055168807638918195064687309515853972998793871278955477490746535897938192225843718081166053758703",
        "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
        "display": 0.04567026562306664
      },
      "side_bounds": [
        {
          "side": "plus",
          "q_upper": {
            "numerator": "299899726134136033086691284858201834303401998031886093088572005887973498077192879498983850477508026315697422587137450097275711499782597229846228935",
            "denominator": "6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042048",
            "display": 4.4735086854040276e-08
          },
          "G_upper": {
            "numerator": "468064430754398657958044384564427798594809040213109465023605740122774162484567136554593551152708100048444552969222588064192706224148470149107764085005",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 3.49098400872157e-05
          },
          "q_normal_error_upper": {
            "numerator": "1874357021100533584063784377251718607219359974838661062746042964532312464424808896374867091564174956377988093835000314407451754877092358777039979942565",
            "denominator": "6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042048",
            "display": 0.0002795918663057039
          },
          "radial_derivative_error_L2_upper": {
            "numerator": "4216778472955465826085613139067865013033528989890431590515691669187399091334184929304327734281058012804420740639223216879096215978333187703187723970135",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 0.0003145017063929196
          },
          "f_error_upper": {
            "numerator": "15465919596820008690799186315426758674692722858902716827922835176440153612863810236348520122170882831335506277875096477824779502355885166337726065914875",
            "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
            "display": 0.042185178724363025
          }
        },
        {
          "side": "minus",
          "q_upper": {
            "numerator": "193354183676852613779732481377531065801400952114231256412980774723684920721927340468050359534692718878466220732829715975137654957398010332606489",
            "denominator": "52374249726338269920211035149241586435466272736689036631732661889538140742474792878132321477214466514414186946040961136147476104734166288853256441430016",
            "display": 3.6917795421824923e-09
          },
          "G_upper": {
            "numerator": "9667183520538999048480038627015929052212154097279389170289066436468930999928925992386816374170923907987605431688629641156066113339988282970834304733",
            "denominator": "3351951982485649274893506249551461531869841455148098344430890360930441007518386744200468574541725856922507964546621512713438470702986642486608412251521024",
            "display": 2.884045944288937e-06
          },
          "q_normal_error_upper": {
            "numerator": "9678011354824902794851703645973070791897032550597786120648193359853457355489353923453027194304866700244799540049668105250673822017602571549460268117",
            "denominator": "418993997810706159361688281193932691483730181893512293053861295116305125939798343025058571817715732115313495568327689089179808837873330310826051531440128",
            "display": 2.3098210011106773e-05
          },
          "radial_derivative_error_L2_upper": {
            "numerator": "87091274359138221407293667794800495387388414502061678135474613315296589843843757380011033928609857509946001752085974483161456689480808855366516449669",
            "denominator": "3351951982485649274893506249551461531869841455148098344430890360930441007518386744200468574541725856922507964546621512713438470702986642486608412251521024",
            "display": 2.5982255955395712e-05
          },
          "f_error_upper": {
            "numerator": "319425420213712481320144069692195004333973644021085099033083407799691145550219268291833462706977759985862299903912514518289672467489637935859996960957",
            "denominator": "91654937021091972360369311511172776262065977289205814105532158306691746299330887536731562585125316400224827155571681988258083183284791005493198772502528",
            "display": 0.0034850868987036142
          }
        }
      ]
    }
  ],
  "strict_actual_decrease": true,
  "absolute_decrease_lower": {
    "numerator": "466352081251177134778456840945177628451510448585285632392523909855313394923306089117414581915633224916303500225097132059306085527455412349618551169326843",
    "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
    "display": 1.2720320814356636
  }
}
```


# Actual exact output PHYSICAL_NORM_ENCLOSURES_POST_P512.json

```json
{
  "scope": "Same exact physical escape geometries; refined L96 full continuous original-plane bound, all physical f norms /k",
  "records": [
    {
      "case": 0,
      "physical_f_lower": {
        "numerator": "66054494347902861632552750212283013222994975393682804156753109662706368665874072557597432404565297000438424612293464379114227609643045895332127620178094353",
        "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
        "display": 180.1716756749889
      },
      "physical_f_upper": {
        "numerator": "66087981590458211349784909737471404300379495796203318962147423342599288199031273711117986194646052961539937257958179346738324292431854411715951110755997423",
        "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
        "display": 180.26301620623502
      },
      "sum_f_error_upper": {
        "numerator": "16743621277674858616079762594195538692028617434987057224055168807638918195064687309515853972998793871278955477490746535897938192225843718081166053758703",
        "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
        "display": 0.04567026562306664
      },
      "side_bounds": [
        {
          "side": "plus",
          "q_upper": {
            "numerator": "299899726134136033086691284858201834303401998031886093088572005887973498077192879498983850477508026315697422587137450097275711499782597229846228935",
            "denominator": "6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042048",
            "display": 4.4735086854040276e-08
          },
          "G_upper": {
            "numerator": "468064430754398657958044384564427798594809040213109465023605740122774162484567136554593551152708100048444552969222588064192706224148470149107764085005",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 3.49098400872157e-05
          },
          "q_normal_error_upper": {
            "numerator": "1874357021100533584063784377251718607219359974838661062746042964532312464424808896374867091564174956377988093835000314407451754877092358777039979942565",
            "denominator": "6703903964971298549787012499102923063739682910296196688861780721860882015036773488400937149083451713845015929093243025426876941405973284973216824503042048",
            "display": 0.0002795918663057039
          },
          "radial_derivative_error_L2_upper": {
            "numerator": "4216778472955465826085613139067865013033528989890431590515691669187399091334184929304327734281058012804420740639223216879096215978333187703187723970135",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 0.0003145017063929196
          },
          "f_error_upper": {
            "numerator": "15465919596820008690799186315426758674692722858902716827922835176440153612863810236348520122170882831335506277875096477824779502355885166337726065914875",
            "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
            "display": 0.042185178724363025
          }
        },
        {
          "side": "minus",
          "q_upper": {
            "numerator": "193354183676852613779732481377531065801400952114231256412980774723684920721927340468050359534692718878466220732829715975137654957398010332606489",
            "denominator": "52374249726338269920211035149241586435466272736689036631732661889538140742474792878132321477214466514414186946040961136147476104734166288853256441430016",
            "display": 3.6917795421824923e-09
          },
          "G_upper": {
            "numerator": "9667183520538999048480038627015929052212154097279389170289066436468930999928925992386816374170923907987605431688629641156066113339988282970834304733",
            "denominator": "3351951982485649274893506249551461531869841455148098344430890360930441007518386744200468574541725856922507964546621512713438470702986642486608412251521024",
            "display": 2.884045944288937e-06
          },
          "q_normal_error_upper": {
            "numerator": "9678011354824902794851703645973070791897032550597786120648193359853457355489353923453027194304866700244799540049668105250673822017602571549460268117",
            "denominator": "418993997810706159361688281193932691483730181893512293053861295116305125939798343025058571817715732115313495568327689089179808837873330310826051531440128",
            "display": 2.3098210011106773e-05
          },
          "radial_derivative_error_L2_upper": {
            "numerator": "87091274359138221407293667794800495387388414502061678135474613315296589843843757380011033928609857509946001752085974483161456689480808855366516449669",
            "denominator": "3351951982485649274893506249551461531869841455148098344430890360930441007518386744200468574541725856922507964546621512713438470702986642486608412251521024",
            "display": 2.5982255955395712e-05
          },
          "f_error_upper": {
            "numerator": "319425420213712481320144069692195004333973644021085099033083407799691145550219268291833462706977759985862299903912514518289672467489637935859996960957",
            "denominator": "91654937021091972360369311511172776262065977289205814105532158306691746299330887536731562585125316400224827155571681988258083183284791005493198772502528",
            "display": 0.0034850868987036142
          }
        }
      ]
    },
    {
      "case": 1,
      "physical_f_lower": {
        "numerator": "1169292773644638973048487491308504859819776849483418943916925609305602637527715908314846896506173355103212123858986851619225712060156111847614878176541117",
        "denominator": "6546781215792283740026379393655198304433284092086129578966582736192267592809349109766540184651808314301773368255120142018434513091770786106657055178752",
        "display": 178.605750689216
      },
      "physical_f_upper": {
        "numerator": "1170002833884331106048018441062127069395604423461563287013785263389203918987337919734834391559429820898714948378718980864377801382885274252218611629786691",
        "denominator": "6546781215792283740026379393655198304433284092086129578966582736192267592809349109766540184651808314301773368255120142018434513091770786106657055178752",
        "display": 178.71421013154153
      },
      "sum_f_error_upper": {
        "numerator": "355030119846066499765474876811104787909429499622586925002674503781470356473074925735937454892118921750567817251063218054862531682998609094362994804291",
        "denominator": "6546781215792283740026379393655198304433284092086129578966582736192267592809349109766540184651808314301773368255120142018434513091770786106657055178752",
        "display": 0.054229721162768564
      },
      "side_bounds": [
        {
          "side": "plus",
          "q_upper": {
            "numerator": "725170845645266560873433639020163290584276696378149934617940575425405965710295511652156011003295751941698161925481757691508884608531187330114632803",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 5.40857125515499e-08
          },
          "G_upper": {
            "numerator": "563999765644486355692029750125464775502291363889579027364103745974323163723646196440715303627791496851678623132133257056345761071325844404497546814539",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 4.206502424493643e-05
          },
          "q_normal_error_upper": {
            "numerator": "4517074321075407711462352036476859347052420847991279268455155551822563151549141640107287521099355045077020872190544428754606650762866473547291176945933",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 0.00033689879394735233
          },
          "radial_derivative_error_L2_upper": {
            "numerator": "635134260839986758394297723325290515319339026485107286977407412224610789409098479568500353090893317741087436915334710726369051479274039743973590470059",
            "denominator": "1675975991242824637446753124775730765934920727574049172215445180465220503759193372100234287270862928461253982273310756356719235351493321243304206125760512",
            "display": 0.0003789638181922888
          },
          "f_error_upper": {
            "numerator": "9317961452087171767172902532114001490082448069668293425428907828070851399874382117214063084040114077959735301351969190431614954272917197265156413881143",
            "denominator": "183309874042183944720738623022345552524131954578411628211064316613383492598661775073463125170250632800449654311143363976516166366569582010986397545005056",
            "display": 0.05083174870297979
          }
        },
        {
          "side": "minus",
          "q_upper": {
            "numerator": "48261486919644987192831547459975417880093530798790517740721920119217732435360660028428134018112089389204089102539289764590169264956967615780613721",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 3.599506136410742e-09
          },
          "G_upper": {
            "numerator": "37702156913243399028588624125081392544639780394300632188076143401718272047668627424346459922904053429166164497430849504449708791404367721899821849249",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 2.811955325601447e-06
          },
          "q_normal_error_upper": {
            "numerator": "301955085714384707139058813832870968282278897869996591128794200654580700508396544014970676321359212059053744603164571063949801516089640548509039090039",
            "denominator": "13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903427690031858186486050853753882811946569946433649006084096",
            "display": 2.2520839147766452e-05
          },
          "radial_derivative_error_L2_upper": {
            "numerator": "42457155328453513270955929744744045103364834783037152914608793007037371569508146429914642030532908186027488637574427571049938788436751033801107617411",
            "denominator": "1675975991242824637446753124775730765934920727574049172215445180465220503759193372100234287270862928461253982273310756356719235351493321243304206125760512",
            "display": 2.53327944733679e-05
          },
          "f_error_upper": {
            "numerator": "622881903602690226260394018596932571381577919764140474645978277810318581371715803392185652939215731056163581677800915104535932851043857377007440639005",
            "denominator": "183309874042183944720738623022345552524131954578411628211064316613383492598661775073463125170250632800449654311143363976516166366569582010986397545005056",
            "display": 0.0033979724597887747
          }
        }
      ]
    }
  ],
  "strict_actual_decrease": true,
  "absolute_decrease_lower": {
    "numerator": "534335650380319693863717512803897336841127679835260083981134912910949202583149052446706477237227030110387503085201450709070732201470537207885368910039657",
    "denominator": "366619748084367889441477246044691105048263909156823256422128633226766985197323550146926250340501265600899308622286727953032332733139164021972795090010112",
    "display": 1.457465543447366
  }
}
```


# Additive reproducibility closure

Save the exact three-case JSON fixture as RETAINED_FROZEN_ENDPOINTS.json and the three complete Python code blocks with their stated filenames, in one directory. Only the existing Python standard library is needed. Run the wall program with each integer argument 0, 1 and 2, then run the norm and aggregate programs:

```text
python RETAINED_reproduce_wall.py 0
python RETAINED_reproduce_wall.py 1
python RETAINED_reproduce_wall.py 2
python RETAINED_reproduce_norms.py
python RETAINED_reproduce_aggregate.py
```

These local cases correspond exactly to global endpoints4,5,6. Each wall call encloses both complete obstacle boundaries. The executed source names in the original outputs above are historical input filenames; their beta and primal coefficient entries are exactly the three minimal fixture entries. The reproduction output paths are renamed solely to avoid overwriting those original artifacts. The three mathematical wall records reproduce without alteration; their metadata source filename and case index change to the retained names. Angular and physical exact rational values are unchanged under the same reindexing. The earlier five-endpoint module has its own complete minimal fixture and programs included above. No optimizer, sampled matrix, derivative coefficient array or external package is a reproduction premise.


# Exact axial calculation

At+e3, the exits from the origin are2+r+(1),−2+r−(1); their difference is4+beta+,8−beta−,8=4. At−e3 the opposite difference is4+beta−,0−beta+,0=20000000000000001/5000000000000000. Every ray exit is positive by the proved core bound. Both explicit differences exceed pi. Nothing here estimates an eigenvalue.


# Final retained theorem

## Statement

# Retained finite original-plane response theorem

Fix the original k>0,d∈S² and SAME coefficient-one incidence exp(ikx·d). Choose O∈SO(3), Oe3=d. In normalized y=k O^T x coordinates, each complete obstacle D±^j is the radial solid centered at±2e3 with radius6+sum_(l=0)^8 beta±,l^j B_l^8((omega3+1)/2). Physical obstacles are k^−1 O D±^j. Every following decimal is an exact rational.

beta_plus^0=[-0.03787222063511271, 0.8769244502230195, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^0=[-0.2, 0.6123484839476737, -0.2, -0.2, -0.2, -0.2, -0.2, 1.6397690588037537, 1.8]

beta_plus^1=[-0.08988175332977397, 1.2883089412752744, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^1=[-0.2, 0.6041324670397217, -0.2, -0.2, -0.2, -0.2, -0.2, 1.1397690588037537, 1.8]

beta_plus^2=[-0.2, 1.7874765499310743, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^2=[-0.2, 0.5576871704811842, -0.2, -0.2, -0.2, -0.2, -0.2, 1.6397690588037537, 1.8]

beta_plus^3=[-0.1302261360137773, 1.8, 0.16808606653295932, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^3=[-0.2, 0.5986647749679379, -0.2, -0.2, -0.2, -0.2, -0.2, 1.8, 1.8]

beta_plus^4=[-0.11140348294606822, 1.8, 0.618574009400569, -0.2, -0.2, -0.2, -0.2, -0.2, -0.2]

beta_minus^4=[-0.2, 0.6320833699112625, -0.2, -0.2, -0.2, -0.2, -0.2, 1.8, 1.8]

beta_plus^5=[-0.2, 1.8, 1.221281696707613, -0.2, -0.2, -0.2, -0.2, -0.2, 1.8]

beta_minus^5=[-0.1999999999999998, 0.5565915618571977, -0.2, -0.2, -0.2, -0.2, -0.2, 1.8, 1.8]

beta_plus^6=[-0.2, 1.8, 1.6301136189609675, -0.2, -0.2, -0.2, -0.2, -0.2, 1.8]

beta_minus^6=[-0.1999999999999998, 0.5014412422277188, -0.2, -0.2, -0.2, -0.2, -0.2, 1.8, 1.8]

Let R_j=f+^j−f−^j be the COMPLETE physical far-field difference under s=e^(ikr)f/(4pi r)+O(r^−2). The first four retained steps obey the previously proved exact bounds, here included with their complete proof:

190.42<k||R_0||₂<190.43;
187.99<k||R_1||₂<188.01;
184.97<k||R_2||₂<185.49;
183.08<k||R_3||₂<183.48;
181.27<k||R_4||₂<181.8.

The improved current and two further physical bounds are:

case 4: 36307/200 < k ||R_4||₂ < 72617/400

case 5: 450429/2500 < k ||R_5||₂ < 1802631/10000

case 6: 1786057/10000 < k ||R_6||₂ < 1787143/10000

Thus all SIX successive actual full-data residual norms strictly decrease. The two last steps are a larger same-family departure and ONE actual post-update re-solve, not an asserted infinite algorithm. Every intermediate coefficient segment stays in the box[-1/5,9/5]^18. Consequently the complete boundaries remain analytic with reach>3/(20k), bounded support inside B_(10/k), closed B_(7/(2k)) individual cores, a union containing closed B_(5/k), connected individual/common exteriors and protected exclusive balls with own clearance>=1/(20k), opposite clearance>=29/(20k), Hausdorff separation>=17/(10k).

The respective exact upper bounds for the material-speed integrals of the SIX segments are 1/2, 1/2, 9202151663323983/25000000000000000, 5631099285845121/12500000000000000, 2, 817663844506709/2000000000000000 (each divided by k). Their sum is 8454811863307847/2000000000000000/k. These are finite material path costs, not a uniform high-order inverse estimate.

At both endpoints5 and6, the normalized opposite origin-radial exit differences at+e3 and−e3 are4 and20000000000000001/5000000000000000 respectively, both greater than pi. These explicit widths are not claims that all other uniqueness or spectral criteria fail. The initial four steps remain scoped calibrations inside the earlier thin-region mechanism; their exact new arithmetic is not an original terminal advance by itself.

No exact equal-data pair, original all-class uniqueness, near-root, uniform iteration or C∞ zero endpoint is proved. The original full problem remains UNRESOLVED.

## Proof

The complete embedded earlier proof establishes cases0–4, their finite costs and all common geometry bounds. The new fixture uses exactly the same endpoint4 geometry with a higher-order trial, then the exact frozen endpoint5 and6 geometries. All remain in the protected convex coefficient box, so the same geometry proof applies to both added segments. The complete P512 Taylor-jet returns enclose the entire wall values and integrated tangential gradients of the exact L96 outgoing trials. The full signed Green/multiplier proof transfers them into physical far-field errors, without a discrete inverse premise. The P256 angular moment returns enclose the entire translated far-field norms; mixing precisions means only exact rational arithmetic, not a floating conversion. The physical aggregators give the displayed strictly separated norm intervals. Exact Bernstein coefficient differences bound the two extra material path costs, and their addition to the first four costs gives the displayed total. The axial formulas above give the widths. Scaling returns all fields to the original fixed k,d and coefficient-one plane. This proves precisely the finite chain and no uniform continuation or root.

## First open arrow

From this finite chain to uniformly affordable actual real corrections with sufficiently controlled complete responses and high-order geometry to reach a distinct admissible smooth zero endpoint. No such implication is supplied by these six steps.



# MODULE B — COMPLETE CARRYING TEXT

# Complete selected width4 proof, exact inputs, executable arithmetic and actual returns

The full geometry/direct-problem foundations and current/new primal wall certificates are reproduced in Module A. The local numerical case names0/1 here are retained endpoints4/5. Every exact number below is data, not a fitted physical premise.


# Complete packet component A1/SELECTED_FOUNDATION.md

# Selected physical foundation for the width-4 departure

RH_MODE=RETHLAS_ONLY. Author mathematical foundation, extracted from the reviewed full A1 derivation without its first-step calibration claims. Selected physical inputs are MINIMAL_WIDTH4_INPUT.json; full numerical statement and proof binding are FINAL_DEPARTURE_PROOF.md. Original target remains unresolved.

Source PROOF.md SHA256: 94af414eee8007a149551f63beabbff9165499db7e377e74197d7418ddbda113. The only textual specialization in the extracted sections is the selected input-file sentence.

## 1. Exact geometry, normalization, and hypotheses

Choose an orientation-preserving orthogonal O with O e3=d and y=k O^T x. In y coordinates use k=1 and p(y)=exp(i y3), coefficient exactly one. The two complete obstacles have centers c±=±2e3 and boundaries c±+r±(mu) omega, mu=omega3, with r=6+sum beta_j B_j^8((mu+1)/2). The selected current and new beta are the exact finite-decimal strings in MINIMAL_WIDTH4_INPUT.json, sides.plus/minus.current_control and new_control. Current/new primal and selected derivative coefficients are in the same compact fixture. All controls in this proof are exact rational differences newbeta−oldbeta, not the separately rounded optimizer eta.

Every coefficient is in [-1/5,9/5]. Thus 29/5≤r≤39/5 and |grad_S r|≤8. About its own center, (y−c)·nu=r²/sqrt(r²+|grad r|²)>29/10 and |y−c|<8. Area A<512 pi: the density r sqrt(r²+|grad r|²)<128. The original uniform geometry proof also gives reach>3/20, support inside B10, connected exterior, and fixed exclusive balls with own clearance≥1/20 and opposite clearance≥29/20. These are scope restrictions for this candidate family only. The coefficient segment stays in this box. The obstacles have substantial overlapping material, including B_(19/5). There is no separately prescribed disconnected fixed common component C_bg; neither obstacle is a component of the other. Each complete direct solve retains all its own material and wall.

Use s(r theta)=exp(ir)f(theta)/(4 pi r)+O(r^-2), so f=4pi FF1. Physical far fields at fixed original k,d are k^-1 f(O^T theta). Norms and point errors below divide by k; physical normal velocities divide by k. Actual geometry and the coefficient-one plane transform exactly under this change of variables. No change of the target k is made.

Let q_j=partial_nu U_j denote each COMPLETE physical total-field Neumann trace. For a given current obstacle, F maps outgoing Dirichlet boundary data to its f-normalized complete far field. It is used on arbitrary data solely for forward error estimates; physical shape controls below are real and retain the prescribed source −h q.

## 2. Exterior foundations and exact derivative

The complete C087 SUBMITTED_PROOF_REQ3.md Appendix A was read, including the outgoing representation, Rellich argument, connected-exterior uniqueness, combined-layer existence at every real k, and smooth parameter dependence. The complete phase074 SUBMITTED_PROOF_REQ2.md Appendix F0 §§1–3 was read for its explicit multiplier; its proof is summarized with all constants in §3 below. No verifier label is a mathematical premise.

For a smooth real vector field V supported near a complete wall, use T_t=Id+tV, identity near a fixed enclosing sphere. Pulling the total-field variational problem back to the fixed exterior gives coefficient matrices det(DT_t) DT_t^-1 DT_t^-T and det(DT_t), unchanged outer outgoing DtN, and unchanged incident forcing on that sphere. The fixed exterior inverse exists by the complete combined-layer/uniqueness construction. A norm-small perturbation Neumann series proves local differentiability, indeed analyticity in t, of the pulled field. Local boundary regularity then identifies the Euler derivatives on the whole wall. This existence argument is not used to claim a quantitative uniform inverse or remainder constant.

Differentiating U_t(x+tV(x))=0, using grad U=q nu on the complete wall, yields

    v|Gamma = −h q,  h=V·nu,  (Delta+1)v=0, v outgoing.

For the current radial coordinates, V=eta omega and

    h=eta a,  a=omega·nu>0,  partial_r U=a q,
    v|Gamma=−eta partial_r U=−h q.

Hence the two-sided real Jacobian is exactly

    J(eta+,eta−)=F+(−h+q+)−F−(−h−q−).

Both traces and both full direct problems are retained. No opposite-wall value is read inside material and no independent complex loading is optimized.

For later use, differentiating again along this straight material path gives

    z|Gamma=−2 V·grad v−V^T(D²U)V.

Put tau=V−h nu, H=div_Gamma nu, and II(a,b)=a·(D_b nu). On the wall,

    U_nunu=−Hq,  D²U(tau,nu)=tau·grad_Gamma q,
    D²U(tau,tau)=q II(tau,tau),  grad_Gamma v=−grad_Gamma(hq).

Substitution cancels the two tangential derivatives of q and proves

    z|Gamma=−2h Lambda_ext(−hq)
      +[Hh²+2tau·grad_Gamma h−II(tau,tau)]q.                 (2.1)

This is the actual Euler second derivative at the nonspherical current wall. The tau terms cannot be omitted when radial coordinates are used. For a pure fixed normal graph tau=0, (2.1) reduces to the familiar normal formula. Each Lambda_ext is the complete exterior map, including all feedback. A pointwise Hessian formula alone is not a uniform Taylor remainder estimate.

## 3. An explicit reciprocal response bound, including the forward point

For an outgoing solution w with complete boundary value b, the full multiplier from the cited Appendix F0 gives

    ||partial_nu w||_2 ≤ C1 ||grad_Gamma b||_2+C0||b||_2,
    C1=2R/a0+sqrt(R/a0),  C0=2(1+R)/a0.

Here R bounds |y−c| and a0 bounds (y−c)·nu below. The real vector multiplier

    Q=2Re[((y−c)·grad(conj w)+conj w+i|y−c|conj w)grad w]
      −(y−c)(|grad w|²−|w|²)

has divergence |w_r−iw|²+|grad_tan^r w|²≥0. Its integral on a large sphere tends to zero by the outgoing expansion. Decomposing grad w into its normal and tangential parts on the entire wall gives H0²≤R G²+2 B H0, where H0²=integral ((y−c)·nu)|partial_nu w|² and B≤[R G+(1+R)||b||]/sqrt(a0). The positive quadratic root yields the constants above. In the complete box C1<8 and C0<7.

For every observation theta, let P_theta(y)=exp(−iy·theta) and let U^theta=P_theta+s^theta be its full physical sound-soft solution on the SAME obstacle. This is a reciprocal testing field, not a replacement incidence or extra matched measurement. Its normal trace Q_theta obeys

    ||Q_theta||_2 ≤ ||partial_nu P_theta||_2
       +8||grad_Gamma P_theta||_2+7||P_theta||_2 ≤16 sqrt(A). (3.1)

The exact outgoing representation gives

    f_w(theta)=integral_Gamma [b partial_nu P_theta−P_theta partial_nu w].

The outgoing Green identity between w and s^theta has zero infinity term and gives integral b partial_nu s^theta+P_theta partial_nu w=0. Thus

    f_w(theta)=integral_Gamma b Q_theta.                    (3.2)

Equations (3.1)–(3.2) prove, for every smooth b,

    |f_w(theta)|≤16 sqrt(A)||b||_2,
    ||f_w||_L2(S²)≤16 sqrt(4pi A)||b||_2.                  (3.3)

These constants are uniform throughout the frozen coefficient box, including every observation theta=d. A complete wall value bound sup|b|≤b0 therefore gives

    sup_theta|f_w|≤8192pi b0,
    ||f_w||_2≤8192pi sqrt(4pi)b0.                          (3.4)

Unlike a finite angular fit, (3.3) bounds all omitted physical modes simultaneously.

An optional explicit H² estimate is also available. Let L_i be the three rotation vector fields in theta. Because |y|<10, incident derivatives satisfy |L_iP|≤10, |grad_y L_iP|≤11, |L_iL_jP|≤110, and |grad_yL_iL_jP|≤131. Applying the same complete DtN estimate to these differentiated incident fields gives bounds 169sqrt(A) and 1949sqrt(A) for the corresponding derivatives of Q_theta. With the spectral norm ||f||_H²²=sum_(lm)(1+l(l+1))²|f_lm|², the rotation identities give

    ||f_w||_H²≤5862 sqrt(4pi A)||b||_2.                   (3.5)

Indeed 16²+6·169²+9·1949²=34359031<5862². Consequently the physical error beyond global angular degree L is at most the right side of (3.5) divided by 1+(L+1)(L+2). No L²-to-point implication is used.

## 4. Certification of the actual Jacobian from finite outgoing trial fields

The exact decimal-rational trial total field V_j has the complete original plane plus a finite outgoing expansion with its only singularity at c_j inside its own obstacle. Thus V is a valid trial on the entire actual exterior. Write b=V|Gamma, e=U−V. Then e is outgoing with trace −b. If q0=||b||_2 and G=||grad_Gamma b||_2, §3 gives

    ||partial_nu e||_2≤8G+7q0.

Crucially V does NOT have exactly zero trace. Retaining the tangential residual yields

    partial_r e=(omega·nu)partial_nu e−omega_T·grad_Gamma b,
    ||partial_r e||_2≤9G+7q0.                             (4.1)

Let W be any outgoing trial for the selected derivative and let

    d0=sup_Gamma |W+eta partial_r V|.

The actual derivative v has trace −eta partial_r U. Thus its difference from W has full boundary trace

    −(W+eta partial_r V)−eta partial_r e.

The norm of this trace is at most sqrt(A)d0+||eta||_infty(9G+7q0). For axisymmetric complete wall residual bounds sup|b|≤b0, sup|d_mu b|≤b1, the exact metric gives G≤sqrt(A)(5/29)b1 and q0≤sqrt(A)b0. Therefore define

    B=d0+||eta||_infty[(45/29)b1+7b0].                   (4.2)

The complete ACTUAL derivative discrepancy is bounded by

    sup_theta|f_v−f_W|≤8192pi B,
    ||f_v−f_W||_2≤8192pi sqrt(4pi) B.                    (4.3)

The pair's J-error is the sum of the two single-side errors. Its C=(a++a−)/2 error is at most half that sum. These estimates control the actual sources −h_j q_j, not just a collocation derivative, and require no numerical inverse bound.




# Complete packet component A1/FINAL_DEPARTURE_PROOF.md

# Selected width-4 departure: exact physical Jacobian binding

RH_MODE=RETHLAS_ONLY. Exposure HISTORY_AWARE_WITH_EXACT_DEPENDENCIES. Author calculation, separately subject to independent review. Original target UNRESOLVED. This additive object preserves the earlier first-step and eta1.2 certificates and their failed bounds.

## Statement and exact inputs

Use the original fixed k,d and coefficient-one incident plane, and the normalized coordinates, complete obstacles and f=4pi FF1 convention of SELECTED_FOUNDATION.md §1. The current and updated geometries and complete outgoing trial fields are the exact finite-decimal strings in MINIMAL_WIDTH4_INPUT.json: current_control/current_coeffs and new_control/new_coeffs on each side. The original full source records are separately hash-bound as provenance. The original k,d and unit incident coefficient are unchanged; the listed beta geometry does change. The real degree-8 radial velocity on each side is the exact rational difference of these endpoint coefficients, not an independently rounded optimizer direction. The actual normal velocity is h=eta(omega·nu)/k.

The executed MINIMAL_WIDTH4_GEOMETRY_BINDING.json checks that these differences equal the compact fixture eta exactly, that both endpoints and hence their entire coefficient segment lie in [-1/5,9/5]^18, and that the maximum coefficient speed equals 2. For the plus side, the rigorous radial bounds are |eta|≤2, |eta_mu|≤8, |eta_mumu|≤28, and second derivative along any unit-speed great circle≤36. The corresponding exact minus bounds are recorded in that JSON; its amplitude is less than .076. These are bounds for the specified radial coordinate control, not an asserted C² bound for a different normal parameterization.

At the selected endpoint, the positive axial difference width is exactly 4 and the negative axial difference width is exactly 20000000000000001/5000000000000000. Both exceed pi because pi<22/7. Widths in original coordinates divide by k. The established Bernstein-box theorem retains smooth embedded walls, complete connected exteriors, quantitative reach, fixed protected distinctness balls, and overlapping material along the segment. A positive width does not itself certify descent or attainability.

The selected actual residual, derivative and common variation are

    R=f_plus−f_minus,
    J=F_plus(−h_plus q_plus)−F_minus(−h_minus q_minus),
    C=[F_plus(−h_plus q_plus)+F_minus(−h_minus q_minus)]/2.

Here q_j is the current COMPLETE physical total-field normal derivative, and every F_j is its whole outgoing exterior response. The executed MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json and MINIMAL_WIDTH4_ANGULAR_BOUNDS.json give the following conservative rational outer bounds at normalized k=1:

| Actual quantity | Outer enclosure |
|---|---:|
| Current residual norm | (181.53871580,181.53873368) |
| Selected updated residual norm | (180.21723578,180.21745610) |
| Updated/current ratio | <0.992721885 |
| J norm | (19.16364653,19.17497249) |
| C norm | (10.86629599,10.87195897) |
| Linear residual norm | (181.10066210,181.11200594) |
| Re<R,J> | (−263.16161349,−261.10517178) |
| Full-step nonlinear remainder norm | (2.53149140,2.54305556) |
| Uniform-angle J error | <0.001597497 |
| Uniform-angle C error | <0.000798749 |
| J H² norm | (553.5448,557.6945) |
| C H² norm | (261.3989,263.4737) |
| Actual J tail beyond global degree128 | <0.000123712 |
| Actual C tail beyond global degree128 | <0.000061856 |

Thus both actual first-order descent and actual finite endpoint descent hold for the same two real controls. Norms, point values and tails divide by the original k; the slope pairing divides by k². The full-step remainder is not a uniform second-order remainder on a neighborhood.

## Dependencies and proof of the physical error transfer

SELECTED_FOUNDATION.md §§2–4 gives the complete Euler differentiation, full exterior multiplier, reciprocal point/L²/H² response bounds and tangential trace-error correction, extracted from the original PROOF.md derivation. These are mathematical premises reproduced there, rather than a reliance on an author or verifier status. C087 Appendix A is the reused direct-problem foundation. The geometry and terminating outgoing Hankel formulas are the old phase074 results; neither their reuse nor a change in interval precision is claimed as new mathematics.

For completeness, write the current exact outgoing trial total field as V=p+V_sc and its complete wall residual as b. The true difference e=U−V is outgoing with trace −b. With q0=||b||_L²(Gamma), G0=||grad_Gamma b||_L²(Gamma), the uniform complete-wall multiplier gives

    ||partial_nu e||₂≤8G0+7q0,
    ||partial_r e||₂≤9G0+7q0.

The second inequality keeps the exact term −omega_T·grad_Gamma b. It does not treat V as an exact zero-wall field.

Let W be the fixed outgoing derivative trial obtained by summing all nine current derivative columns with the exact real coefficient differences. Its complete-wall defect is d=W+eta partial_r V. The true derivative v has trace −eta partial_r U, so

    ||(v−W)|Gamma||₂≤sqrt(512pi)||d||_infty
        +||eta||_infty(9G0+7q0) = T.

Reciprocity with the actual complete solution for a testing plane gives a testing normal trace of norm≤16sqrt(512pi). It follows uniformly in every observation angle that

    |f_v−f_W|≤16sqrt(512pi)T,
    ||f_v−f_W||₂≤16sqrt(4pi·512pi)T.

For each primal endpoint the analogous far-field error is≤16sqrt(4pi·512pi)q0. The H²/tail bounds in PROOF.md §3 apply to the same trace discrepancy; they control the omitted physical angular content. The derivative pair errors add, and the C errors are half their sum. No L²-to-point inference and no independently chosen complex load occur.

The sharper integrated q0,G0 bounds use the exact radial metric. With s²=r²+(1−mu²)r_mu²,

    dS=2pi r s dmu,
    |grad_Gamma b|²=(1−mu²)|b_mu|²/s².

Since rs<128 and r/s≤1, cellwise rigorous Taylor bounds v_c,d_c on midpoint cells of radius delta=1/512 give

    q0²≤256pi sum_c 2delta v_c²,
    G0²≤2pi sum_c 2delta(1−mu_c²−delta²/3)d_c².

These are continuous integral bounds, including both poles. The weight is the exact integral of 1−mu² on the cell; no sampled quadrature is a proof premise. A2 uses the rational upper bound 22/7 for pi.

## Exact computation and arithmetic repair

The final source script minimal_width4_derivative_certificate.py uses all 97 exact outgoing coefficients of the unchanged refined current field, 512 real cells, degree-20 jets and a proved complex Cauchy radius 1/64. The source is W+eta partial_r V on the OLD wall. The endpoint trace file is used only to control the NEW actual field. This separation avoids applying the old q at the new wall or continuing a true field through material.

The local trial on a side centered at c=±2e3 uses the local incident factor exp(i r mu). Its global total field and derivative trial carry the common factor exp(±2i). That unit-modulus factor leaves every boundary/source norm unchanged. Its translated far field carries exp(±2i(1−mu)), which is retained in every cross integral and forward evaluation. Thus the two local calculations use exactly the one prescribed global plane exp(i y3).

The all-angle script minimal_width4_directional_norm_certificate.py integrates the degree-96 trial polynomials together with the complete translation cross factor. The explicit exponential remainder controls the infinite global angular tail. Exact forward values are computed directly. The outward interval denominator is 2^512. The physical binder combines these source, endpoint and norm certificates by triangle and Cauchy–Schwarz inequalities, and includes carrying input hashes. Every norm/point quantity scales by 1/k; pairings scale by 1/k². Root's squared-norm derivative is twice the Re<R,J> reported here.

The separate minimal_width4_angular_bounds.py makes the angular regularity and omitted-mode bounds numerical. For a zonal factor exp(s mu)P(mu), s=±2i, it computes (I−Delta_{S²}), with Delta_{S²} the sphere's Laplace–Beltrami operator, exactly as exp(s mu) times

    P−(1−mu²)(P''+2sP'+s²P)+2mu(P'+sP).

Its exact complete L² norm is the spectral H² norm. Here E_J denotes specifically the sum of the two source-derived bounds 16sqrt(4pi·512pi)T_j above. Applying SELECTED_FOUNDATION.md(3.5) to those SAME two boundary discrepancies gives H² error at most (5862/16)E_J; for C use half. This is not an implication from an arbitrary L² error to H². For every nonnegative integer M, truncate exp(±2i mu) at degree M. Its uniform remainder is at most 8·2^(M+1)/(M+1)!, using exp(2)<8. Thus the trial tail beyond global degree 96+M is bounded by that factor times the sum of the two local polynomial L² norms, with the full 4pi normalization. A polynomial of degree 96+M has no larger spherical harmonic degree. Add the actual error's H² bound divided by 1+(97+M)(98+M). This proves the complete physical tail bound without dropping translation modes or assuming the true far field is band limited.

The earlier L72 eta1.2 attempt gave an interval crossing zero for Re<R,J>; that is missing precision evidence, not a false-direction proof. Its source, outputs and ESCAPE_L72_INSUFFICIENCY.md are preserved. The degree-96 P256 repair also produced conservative but useless bounds: the reciprocal Hankel lower-scale quantity near 1e−104 lies below the 2^-256 arithmetic quantum, so upward rounding inflated the Cauchy majorant. Raising only the exact integer precision to P512 repairs that enclosure. All P256 sources and actual outputs remain intact. The eta1.2 P512 result is separately preserved and is not silently replaced by this width-4 endpoint.

The eta1.2 and width-4 calculations are separate departures from the same current pair, not consecutive steps along one path. In particular, the proof does not infer monotone descent between those two new endpoints.

The compact fixture MINIMAL_WIDTH4_INPUT.json has SHA256 ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382. It retains only exact current/new controls, exact eta, both current/new primal coefficient arrays, and both selected derivative coefficient arrays. Every selected coefficient is the exact rational sum of eta times the nine original derivative columns. LEXICAL_INPUT_BINDING.json independently reparses the original JSON numbers directly as Fractions and checks all1218 scalar equalities. The proof itself needs only the resulting W as an outgoing trial, so no inverse matrix or unused column is a mathematical premise. The compact source and norm scripts were actually rerun; their completed outputs reproduce the stated physical bounds. The older full-input scripts/outputs and their inherited scope label remain preserved outside this selected compact numerical scope.

## Hostile tests, limitations and first open arrow

At zero real control the selected derivative trial and actual J vanish. For a diagonal pair with equal controls the two actual derivative responses cancel. A common translation by a has derivative i(d−theta)·a R and preserves the L² residual norm, so that gauge is not counted as descent. No division by q is used, so its zeros cause no error-estimate singularity. The common C is generated by these same two controls and is not prescribed independently. The executed MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json checks the already supplied optical derivative identity with a separately bounded forward-point error; it encloses L_M(C) in (−0.837873,−0.822107) at normalized k=1. The identity is reused consistency only.

SUP_NORM_REMAINDER_OBSTRUCTION.md proves that an amplitude-only uniform quadratic remainder is impossible on all smooth real graph controls, even within a fixed C^m neighborhood; it also treats H^s for s<1/2. It does not exclude a useful stronger-norm remainder or a finite-dimensional one. The finite departure proved here supplies neither a controlled iteration nor an exact root, and no original uniqueness/counterpair conclusion follows.

The full equation under examination remains J approximately equal to −R, with both real wall controls. A negative Re<R,J> is weaker than solving that equation. The selected linear residual norm remains about 181.106/k against the current residual about 181.539/k; this direction is a certified descent, not a claim of approximate cancellation or a bounded inverse.

The first open arrow is uniform realization of further residual-decreasing real controls with bounded higher-order cost and a useful complete second remainder throughout a nondegenerate neighborhood.

## Reproduction

With the installed interpreter, run minimal_width4_geometry.py, minimal_width4_derivative_certificate.py, minimal_width4_directional_norm_certificate.py, then minimal_width4_physical_enclosures.py after the two A2 wall certificates exist, and finally minimal_width4_optical_consistency.py and minimal_width4_angular_bounds.py. Exact selected inputs, source hashes, raw logs and intermediate failures remain in A1/A2. Do not infer final carrying inequalities from a file's existence; inspect the actual interval endpoints and the exact sign checks.



# Complete packet component A1/MINIMAL_WIDTH4_INPUT.json

```json
{
  "scope": "Exact complete current and updated outgoing trial fields and selected real width-4 derivative trial; no grids, solver inverse or unused derivative columns.",
  "normalization": "y=k O^T x, Oe3=d, p=exp(iy3), centers plusminus2e3, f=4pi FF1; all decimals are exact rationals.",
  "raw_input_sha256": {
    "REFINED_ESCAPE_BEFORE.json": "e175cc80bd310a3543acb2f8527d400806ed25a1b16e603f6e52ae0c5d6d6022",
    "REFINED_LARGER_RESPONSE.json": "cce9713c88a6826518d7b7c2cc14ef8034a9c46b0464b680d6d7e614994be032"
  },
  "sides": {
    "plus": {
      "current_control": [
        "-0.11140348294606822",
        "1.8",
        "0.618574009400569",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2"
      ],
      "new_control": [
        "-0.2",
        "1.8",
        "1.221281696707613",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "1.8"
      ],
      "eta": [
        "-0.08859651705393178",
        "0",
        "0.602707687307044",
        "0",
        "0",
        "0",
        "0",
        "0",
        "2"
      ],
      "current_coeffs": [
        [
          "-0.0905807389197569",
          "-0.012838996061055902"
        ],
        [
          "0.357646772480324",
          "0.4763884667035748"
        ],
        [
          "-0.5766428067733946",
          "0.20681432551707482"
        ],
        [
          "0.10536944695680871",
          "0.5390533617332681"
        ],
        [
          "-1.3624846173318603",
          "0.367441809288761"
        ],
        [
          "-0.737707184323893",
          "-1.6788884120957723"
        ],
        [
          "1.8067802964582516",
          "-0.5400180860369241"
        ],
        [
          "-0.12574283987288493",
          "1.4090445609225442"
        ],
        [
          "-0.7249415216273314",
          "-0.530577880732009"
        ],
        [
          "0.5979870603647961",
          "-0.16764219521902815"
        ],
        [
          "-0.2242066355537287",
          "0.43918374515368874"
        ],
        [
          "-0.13017926548497277",
          "-0.3721297471292508"
        ],
        [
          "0.27948557496849974",
          "0.1180458275993911"
        ],
        [
          "-0.2119365015133368",
          "0.10334958621494077"
        ],
        [
          "0.053816706039556635",
          "-0.18039962303954415"
        ],
        [
          "0.07226266342187844",
          "0.130275551785412"
        ],
        [
          "-0.1115646950476549",
          "-0.03006602593294376"
        ],
        [
          "0.07674736144719566",
          "-0.04749488228163233"
        ],
        [
          "-0.014921536698904723",
          "0.07021290533563636"
        ],
        [
          "-0.030963313858778967",
          "-0.04759289661232406"
        ],
        [
          "0.043239677934412864",
          "0.009106531273636071"
        ],
        [
          "-0.028623930913827547",
          "0.019209649131682976"
        ],
        [
          "0.005034221241637208",
          "-0.026807332217999174"
        ],
        [
          "0.012036194469348171",
          "0.017877118223665712"
        ],
        [
          "-0.016469678960903268",
          "-0.0033710727746339023"
        ],
        [
          "0.010931783881471238",
          "-0.007231560101740362"
        ],
        [
          "-0.0020642929377392145",
          "0.010128027330974164"
        ],
        [
          "-0.004415494041174923",
          "-0.006863460970480998"
        ],
        [
          "0.0062103056324319065",
          "0.0014528677513115475"
        ],
        [
          "-0.0042451532650605054",
          "0.00258931236733456"
        ],
        [
          "0.0009459031528603048",
          "-0.0037965454615621562"
        ],
        [
          "0.0015472282068580423",
          "0.0026726269879403628"
        ],
        [
          "-0.0023224412342954023",
          "-0.0006721067510946931"
        ],
        [
          "0.001664509129294539",
          "-0.0008860961633078337"
        ],
        [
          "-0.00044852396978729896",
          "0.0014119325972920267"
        ],
        [
          "-0.0005176406297756153",
          "-0.0010482448971398724"
        ],
        [
          "0.0008608510350609158",
          "0.00031555495271415334"
        ],
        [
          "-0.0006550420036647528",
          "0.0002881151628143557"
        ],
        [
          "0.00021161758424239583",
          "-0.0005201981515119807"
        ],
        [
          "0.00016353103151961137",
          "0.00041182723372634316"
        ],
        [
          "-0.0003157277504211726",
          "-0.0001465500165353166"
        ],
        [
          "0.00025752977628694666",
          "-0.00008735876332464168"
        ],
        [
          "-0.00009791582925301895",
          "0.00018944261584037458"
        ],
        [
          "-0.00004743643741603622",
          "-0.00016139298265697259"
        ],
        [
          "0.00011429390528575508",
          "0.0000667247177579149"
        ],
        [
          "-0.00010079758830280773",
          "0.000023587605357705488"
        ],
        [
          "0.000044272467057341735",
          "-0.00006799381542791136"
        ],
        [
          "0.000011745008138658135",
          "0.00006289479869669034"
        ],
        [
          "-0.00004070499314399425",
          "-0.00002972768553413452"
        ],
        [
          "0.00003917307336528728",
          "-0.000004916586972402972"
        ],
        [
          "-0.00001956884507289261",
          "0.000023959991267630332"
        ],
        [
          "-0.0000018498476760834418",
          "-0.00002431369852364734"
        ],
        [
          "0.000014200166617704235",
          "0.000012968659741534045"
        ],
        [
          "-0.000015083885301699577",
          "0.0000002030954464711153"
        ],
        [
          "0.000008468740435292224",
          "-0.000008246166800181896"
        ],
        [
          "-0.00000036177790609598474",
          "0.00000930482295767837"
        ],
        [
          "-0.000004822391447467822",
          "-0.00000554721579265397"
        ],
        [
          "0.000005743860487481631",
          "0.0000005947756019622126"
        ],
        [
          "-0.0000035942415333968362",
          "0.0000027503908741719436"
        ],
        [
          "0.0000005632859704747084",
          "-0.0000035184674549957535"
        ],
        [
          "0.0000015790490007012958",
          "0.000002329560739071527"
        ],
        [
          "-0.0000021589128440758855",
          "-0.0000004922934056108443"
        ],
        [
          "0.000001497995732049317",
          "-0.0000008779008073461626"
        ],
        [
          "-0.0000003812532023113704",
          "0.0000013118549946809263"
        ],
        [
          "-0.0000004905216855889789",
          "-0.0000009613764358412917"
        ],
        [
          "0.0000007992288784189536",
          "0.0000002905985950688797"
        ],
        [
          "-0.0000006135296125892291",
          "0.0000002620943454526756"
        ],
        [
          "0.00000020907560322977627",
          "-0.0000004809709447092712"
        ],
        [
          "0.0000001402254759405638",
          "0.0000003898302632008326"
        ],
        [
          "-0.0000002906039834375059",
          "-0.0000001495955294162772"
        ],
        [
          "0.00000024670195421066186",
          "-0.00000006970387753315268"
        ],
        [
          "-0.00000010304911222862538",
          "0.0000001725650856812447"
        ],
        [
          "-0.000000034575803621763084",
          "-0.00000015477073500888434"
        ],
        [
          "0.00000010332636759260796",
          "0.00000007074710935085472"
        ],
        [
          "-0.00000009679244438115939",
          "0.000000014419350511818913"
        ],
        [
          "0.000000046777154130485034",
          "-0.00000005989393387697016"
        ],
        [
          "0.000000006204011901641348",
          "0.000000059341680845893423"
        ],
        [
          "-0.0000000355777575588328",
          "-0.00000003087378367893444"
        ],
        [
          "0.00000003629042877222579",
          "-0.0000000009556904272875986"
        ],
        [
          "-0.00000001919162772653561",
          "0.00000001950741440129049"
        ],
        [
          "-0.00000000028450822020016046",
          "-0.000000021150615759693572"
        ],
        [
          "0.000000011543443569954681",
          "0.00000001200873666252981"
        ],
        [
          "-0.000000012335748751225922",
          "-0.0000000010635045220869843"
        ],
        [
          "0.000000006673027503707171",
          "-0.000000005532499500802407"
        ],
        [
          "-0.00000000024882871023816794",
          "0.000000006449368673590961"
        ],
        [
          "-0.0000000032785810866368447",
          "-0.0000000038394987718247905"
        ],
        [
          "0.00000000341930519571708",
          "0.0000000006894736236509876"
        ],
        [
          "-0.0000000017465787888283826",
          "0.0000000011509895488780662"
        ],
        [
          "0.00000000007681610974854113",
          "-0.0000000014363196612317716"
        ],
        [
          "0.0000000006889010387930076",
          "0.0000000008724623134808489"
        ],
        [
          "-0.0000000006390310634883072",
          "-0.0000000002348832826891073"
        ],
        [
          "0.00000000028380421830710547",
          "-0.00000000010587305189544278"
        ],
        [
          "-0.000000000013810527303118682",
          "0.000000000165160230854996"
        ],
        [
          "-0.0000000000730166875459549",
          "-0.0000000001034693545036179"
        ],
        [
          "0.00000000005451062188889725",
          "0.00000000004000889002076157"
        ],
        [
          "-0.000000000020104067690451023",
          "-0.000000000009394511174238359"
        ],
        [
          "0.0000000000034337489741422",
          "0.000000000001033373051922915"
        ]
      ],
      "new_coeffs": [
        [
          "-0.10780860472067272",
          "-0.021289757070303346"
        ],
        [
          "0.3920431909271646",
          "0.49769149317683636"
        ],
        [
          "-0.6151966419566991",
          "0.19639481336655415"
        ],
        [
          "0.07729988654102227",
          "0.5020573261118781"
        ],
        [
          "-1.2341978568226757",
          "0.3606919357396518"
        ],
        [
          "-0.869427177638795",
          "-1.6189344472332008"
        ],
        [
          "1.9423743801283448",
          "-0.7063146518281814"
        ],
        [
          "0.04109202411843065",
          "1.6493106931575165"
        ],
        [
          "-0.9720773547488248",
          "-0.4011008136262212"
        ],
        [
          "0.6684023811591127",
          "-0.2890763912816516"
        ],
        [
          "-0.25252764643113307",
          "0.7290181251214644"
        ],
        [
          "-0.45096915889989647",
          "-0.41909156511720913"
        ],
        [
          "0.3420954629252934",
          "0.004069232065922731"
        ],
        [
          "-0.343669790184756",
          "0.27228868878467893"
        ],
        [
          "-0.15456788989095843",
          "-0.3432361481808091"
        ],
        [
          "0.13264014583111497",
          "0.07946081025392354"
        ],
        [
          "-0.2706423253457483",
          "0.017802984648994706"
        ],
        [
          "-0.007994070598111535",
          "-0.22053006143487477"
        ],
        [
          "0.012558695284611242",
          "0.06158332572349221"
        ],
        [
          "-0.15797423712043487",
          "-0.08519745015782672"
        ],
        [
          "0.03586144561194326",
          "-0.11719978302199063"
        ],
        [
          "-0.0354694590135726",
          "0.018083159982241494"
        ],
        [
          "-0.06812241446574227",
          "-0.09983650817052019"
        ],
        [
          "0.03168393041949093",
          "-0.05503476865961062"
        ],
        [
          "-0.03958734907716479",
          "-0.016016480410573915"
        ],
        [
          "-0.016490093000375072",
          "-0.07813703289569246"
        ],
        [
          "0.016053417676151458",
          "-0.026873013426427717"
        ],
        [
          "-0.026044060348976765",
          "-0.03137044827774484"
        ],
        [
          "0.004967830755016878",
          "-0.05076714840025143"
        ],
        [
          "0.00465963771386663",
          "-0.017516090471174667"
        ],
        [
          "-0.011117974750993713",
          "-0.03213302712800723"
        ],
        [
          "0.009688379337693339",
          "-0.030037179369965677"
        ],
        [
          "0.00006032914947891246",
          "-0.015114885585326594"
        ],
        [
          "-0.0012072750787665359",
          "-0.02581059148990829"
        ],
        [
          "0.00795697415303005",
          "-0.01760610846223945"
        ],
        [
          "-0.0002345407842861681",
          "-0.013703889774593211"
        ],
        [
          "0.003314105683350528",
          "-0.018106511090321346"
        ],
        [
          "0.005187538244664179",
          "-0.011088518852918752"
        ],
        [
          "0.0009293667210984272",
          "-0.01156611715702817"
        ],
        [
          "0.004326261036191466",
          "-0.011795035925966904"
        ],
        [
          "0.00324228978502734",
          "-0.007749799753780528"
        ],
        [
          "0.0019306514541878523",
          "-0.008920627097947952"
        ],
        [
          "0.0037553791955769397",
          "-0.007511347946803349"
        ],
        [
          "0.0022362032426126942",
          "-0.005794888513301349"
        ],
        [
          "0.002295189716859822",
          "-0.006386352781009837"
        ],
        [
          "0.00280707305773003",
          "-0.004883409532870245"
        ],
        [
          "0.0017737287385744718",
          "-0.004380871655255513"
        ],
        [
          "0.0021460908335371224",
          "-0.004352753781238355"
        ],
        [
          "0.0019975084652975217",
          "-0.003316305224607324"
        ],
        [
          "0.0015092006097127163",
          "-0.0032342280354740733"
        ],
        [
          "0.0017559197235860952",
          "-0.002903760372263839"
        ],
        [
          "0.0014344605443021912",
          "-0.0023416099993326042"
        ],
        [
          "0.0012753990970767767",
          "-0.0023094866992858605"
        ],
        [
          "0.0013328346602104939",
          "-0.0019430925042232055"
        ],
        [
          "0.0010649329438167379",
          "-0.0016835294447826328"
        ],
        [
          "0.0010346251975781116",
          "-0.0016041243602939051"
        ],
        [
          "0.0009767539570731392",
          "-0.0013238854738306565"
        ],
        [
          "0.0008121563307455067",
          "-0.001208004915865514"
        ],
        [
          "0.0008026509215245128",
          "-0.0010971039699795532"
        ],
        [
          "0.0007097273867476764",
          "-0.0009202189358549824"
        ],
        [
          "0.0006234507524183838",
          "-0.0008556957293543349"
        ],
        [
          "0.0006005196569093455",
          "-0.0007479879551520674"
        ],
        [
          "0.0005174724900968871",
          "-0.0006472258456768372"
        ],
        [
          "0.0004725398881406626",
          "-0.0005967455716992076"
        ],
        [
          "0.0004373072628423969",
          "-0.0005119108548480903"
        ],
        [
          "0.00037728973753309476",
          "-0.000454842500213727"
        ],
        [
          "0.00034849669350868424",
          "-0.00040983910560098244"
        ],
        [
          "0.00031064593464640976",
          "-0.00035081888919990953"
        ],
        [
          "0.00027054835696998164",
          "-0.0003149471752959276"
        ],
        [
          "0.000246501886914418",
          "-0.00027632992939134564"
        ],
        [
          "0.00021305908918067235",
          "-0.00023748702999164717"
        ],
        [
          "0.00018582442322126176",
          "-0.0002113103631722501"
        ],
        [
          "0.00016387379157289825",
          "-0.00018062192427220473"
        ],
        [
          "0.0001376520802293851",
          "-0.00015494951980677798"
        ],
        [
          "0.00011814532728220473",
          "-0.00013423391580337393"
        ],
        [
          "0.00009938316970354086",
          "-0.00011159823248658258"
        ],
        [
          "0.00008071540313725256",
          "-0.00009416091554196886"
        ],
        [
          "0.00006673191726184086",
          "-0.00007816470414520486"
        ],
        [
          "0.00005281017112906148",
          "-0.000062769202746316"
        ],
        [
          "0.000040986013693745645",
          "-0.00005107271007877228"
        ],
        [
          "0.00003188778520708684",
          "-0.00003998705086528312"
        ],
        [
          "0.000023360720466768913",
          "-0.00003063419593091022"
        ],
        [
          "0.000017033386340021153",
          "-0.000023495179859035337"
        ],
        [
          "0.000012135953658442285",
          "-0.000017037126326538012"
        ],
        [
          "0.000008056625627016512",
          "-0.00001223714648385363"
        ],
        [
          "0.00000539520847096634",
          "-0.000008607070470440926"
        ],
        [
          "0.000003389328491077843",
          "-0.000005644580716512107"
        ],
        [
          "0.000001977582619581138",
          "-0.0000037134557228344297"
        ],
        [
          "0.0000011769546774260717",
          "-0.0000023038376496653575"
        ],
        [
          "0.000000609683518675667",
          "-0.0000013192834297894895"
        ],
        [
          "0.0000002982899152242486",
          "-0.0000007684153623581229"
        ],
        [
          "0.00000014876770630422117",
          "-0.00000039170014133962557"
        ],
        [
          "0.000000053723732133181186",
          "-0.00000018443484746036577"
        ],
        [
          "0.000000020615140707957017",
          "-0.000000089591642301174"
        ],
        [
          "0.000000007305667010765372",
          "-0.00000003089401336435421"
        ],
        [
          "0.0000000006098083867077709",
          "-0.000000010515556836611933"
        ],
        [
          "0.00000000032193174538595463",
          "-0.0000000036541594699161657"
        ]
      ],
      "selected_derivative_coeffs": [
        [
          "-0.0145494833478194043214741241283242",
          "-0.011037134379251135665178745938597"
        ],
        [
          "0.0349641484111272037037418925891746",
          "0.0248835359781008270547093015045152"
        ],
        [
          "-0.0363471732708876842317926671475916",
          "-0.013996599696814268064833490805438"
        ],
        [
          "-0.01486799001419353898917168939022",
          "-0.033380139888187057444157118595908"
        ],
        [
          "0.12058023594534715178946805834888194",
          "0.0069118169869489494120882705477826"
        ],
        [
          "-0.1321230584406235329526586643898968",
          "0.0514302272471447958511926868994"
        ],
        [
          "0.1372781257539412645625296252341382",
          "-0.1718430479475254982801598272095672"
        ],
        [
          "0.1575591226757654387311963210632397",
          "0.212494979661479825912567215078578"
        ],
        [
          "-0.21069080397918773978351672301034",
          "0.06892141528353071083193603212535"
        ],
        [
          "0.1198033884226616861921838852741572",
          "-0.1511186253582362655660455510606156"
        ],
        [
          "0.0285832854769549464736508467132556",
          "0.2273495729488332974226079077136293"
        ],
        [
          "-0.1912253789094906602565464463419156",
          "-0.0826757059738832290008238416867592"
        ],
        [
          "0.153202747120235598173744703088084",
          "-0.084665990213354340631498429541816"
        ],
        [
          "-0.0412616511588602466651735780647834",
          "0.1516122789028882571558280971313354"
        ],
        [
          "-0.0722978137907155939163999021885234",
          "-0.11808528329176799107840175233763468"
        ],
        [
          "0.1162840951027954912435487769922128",
          "0.0203561013685733597170087350990428"
        ],
        [
          "-0.0796275090030321979438090312346188",
          "0.0635015978204606671401371651138238"
        ],
        [
          "0.00728999732003586187933623547637",
          "-0.0877214017695272127861301458774095"
        ],
        [
          "0.0487834558935600048695879362653978",
          "0.05585747423943613127001828121331034"
        ],
        [
          "-0.0615920641221233784520675785818063",
          "-0.002373591221948602913916809631883"
        ],
        [
          "0.03684514399485526985497543255166048",
          "-0.0364521345915860010894572450555016"
        ],
        [
          "0.000386098343827159865648656936834",
          "0.0437421814809997122131330683402759"
        ],
        [
          "-0.025952054927830723143196940483491",
          "-0.0253630777887857887121209167234038"
        ],
        [
          "0.0297541626181478419884314031320743",
          "-0.00068805218478284262786356566087966"
        ],
        [
          "-0.016694957862326247306934603994793714",
          "0.0180870437598465630826971837322264"
        ],
        [
          "-0.0008980621712028811454416138762338",
          "-0.02044716342953319674123994314033712"
        ],
        [
          "0.01232981962071857181537747150330586",
          "0.011440741766908676480677690719726874"
        ],
        [
          "-0.01367342173202873431301833302237726",
          "0.00050700662294058871455463025505494"
        ],
        [
          "0.0075700240155259325832905796656612022",
          "-0.00824759611961457312344987029632738"
        ],
        [
          "0.000365184102292054151115782081982",
          "0.0092102383070272193559857765847995"
        ],
        [
          "-0.00546443224553308565987472437488212",
          "-0.005180129589804318786996762821698964"
        ],
        [
          "0.00609170579840785737854211767973662",
          "-0.0001079671535032652672664658649781"
        ],
        [
          "-0.003444797972602382126772794698644524",
          "0.00355173856544428661408163132238558"
        ],
        [
          "-0.000028392423141980966655215664981532",
          "-0.00404537062110378770720401004193544"
        ],
        [
          "0.00230281578132085187550110200403472",
          "0.002351443183299454117498132613326386"
        ],
        [
          "-0.002653054462409149872864122251652194",
          "-0.00006874511840035246385234390099188"
        ],
        [
          "0.0015675129494687815906188738920216626",
          "-0.001462370841796102293051289911328534"
        ],
        [
          "-0.0000814918773602358645416197973589",
          "0.001741614965279455309077657787630656"
        ],
        [
          "-0.00093046883272747094889944238822098",
          "-0.001065237606536286471546138336723464"
        ],
        [
          "0.001133595985617003188787402157301268",
          "0.000099820721350170568236231943187012"
        ],
        [
          "-0.000709833352474510575026088599199823",
          "0.00057831632447902620829381685316568"
        ],
        [
          "0.000086409214254978918075370907516605",
          "-0.000736484411841181283030556870041758"
        ],
        [
          "0.000361212581317464615501646460128014",
          "0.00047941476196476160015713254564685"
        ],
        [
          "-0.000475832773297808163246696981932062",
          "-0.000078693538122891017064186681754014"
        ],
        [
          "0.0003186181143323007248372034240323154",
          "-0.0002195218370470791325066729446133588"
        ],
        [
          "-0.0000619213431954893083681764890726484",
          "0.000306076625803114059637819965765854"
        ],
        [
          "-0.0001343323117809573421025466339048052",
          "-0.0002136182071978906419549037677860792"
        ],
        [
          "0.0001962434073597995816120189948935972",
          "0.0000503463923247658174585831709177918"
        ],
        [
          "-0.0001413656009030618678835411655888384",
          "0.000079516776441426464897400075936354"
        ],
        [
          "0.0000376563337439230838230448940857556",
          "-0.000124968859834495820477216259344824"
        ],
        [
          "0.0000474378629696416191540904989270616",
          "0.000094020118335018008437713170194525"
        ],
        [
          "-0.0000794711692561495047876094381246348",
          "-0.00002877185472908817991104856538879202"
        ],
        [
          "0.000061886476909841705966606885042377",
          "-0.00002711725708544479162222699595410552"
        ],
        [
          "-0.00002082249918092890880290235348664574",
          "0.000050077254628100059511254635212495"
        ],
        [
          "-0.0000156063452968387889975421926498948",
          "-0.0000408141734786557428855006280693866"
        ],
        [
          "0.0000315603807395128342914995134103684",
          "0.000015282227251862973171236477364260888"
        ],
        [
          "-0.00002670113644651895794996393146296006",
          "0.00000845468319256377614620540979919526"
        ],
        [
          "0.000010799725214906349321562757958159838",
          "-0.0000196615095216029854688069011400512"
        ],
        [
          "0.0000045789931104402548183112753852461",
          "0.00001745737431418502965787612709296492"
        ],
        [
          "-0.000012266123955934758085644458468304",
          "-0.000007701094510932337307912076716548736"
        ],
        [
          "0.00001134479495501719920142882902321732",
          "-0.00000223658310008799719071976419812023"
        ],
        [
          "-0.000005342698667497300344629586919447102",
          "0.0000075445098683794898275367134997752"
        ],
        [
          "-0.00000105268668956845809013976192113494",
          "-0.00000735164840483269490575472610262634"
        ],
        [
          "0.00000465091677767000497344438997898902",
          "0.00000372581215407264056053842017331192"
        ],
        [
          "-0.00000474296083167287953328150442505333",
          "0.000000371299698861433713625214543361754"
        ],
        [
          "0.00000254597828533607235872519355599211",
          "-0.00000281886808592491366831531737912076"
        ],
        [
          "0.000000070796936082990687045256985971416",
          "0.000003045182252302513672746160852863824"
        ],
        [
          "-0.000001711624302533221742886757463384152",
          "-0.000001742045959625993637747960035428564"
        ],
        [
          "0.000001948213337979156580698090541816276",
          "0.000000080238542888761153209776693785848"
        ],
        [
          "-0.000001174716104340626520915773052103864",
          "0.00000102030140070007881672360708975357"
        ],
        [
          "0.000000123461753516338348356679526646159",
          "-0.000001238062181204982164969798102367368"
        ],
        [
          "0.000000605607031891709544816795122764432",
          "0.000000787787318059790047865267064882758"
        ],
        [
          "-0.000000782764869354611310239354128895518",
          "-0.000000125491594720656887606816646425206"
        ],
        [
          "0.000000524250175254127011576138556380144",
          "-0.000000355660312457731057444204974850876"
        ],
        [
          "-0.0000001118021267222285261493530534472918",
          "0.000000490823541075535652074066075761396"
        ],
        [
          "-0.000000201829959597264066928085475974446",
          "-0.000000340896005797938764400539147341118"
        ],
        [
          "0.000000303454231560135062902967320651215",
          "0.00000008253862747338968270477732106052832"
        ],
        [
          "-0.000000223138836861901270764903750626868",
          "0.000000118843224065731943541085068938484"
        ],
        [
          "0.00000006744615106299677949935401128945764",
          "-0.0000001859862033273690568349637561583454"
        ],
        [
          "0.0000000603436757667484622813928748732146",
          "0.0000001363830240616393996752774082609586"
        ],
        [
          "-0.000000109468625881753312575881973776631",
          "-0.0000000393989116351455464925321921591903"
        ],
        [
          "0.0000000870399154731845631435147039423832",
          "-0.0000000377863937110153041455583385906834"
        ],
        [
          "-0.000000032577431242084347678547736267126472",
          "0.000000063993652261189208863749831583321"
        ],
        [
          "-0.0000000142936271713024425705923129663604",
          "-0.0000000468450788429180067936822254258582"
        ],
        [
          "0.000000033937140930578574680350947735367",
          "0.000000013735103237730840706253021463604606"
        ],
        [
          "-0.0000000286596355278987325332986449581165",
          "0.0000000109156327281805590935672583354796"
        ],
        [
          "0.00000001236650139371390851585713627440226",
          "-0.0000000179568762959804023972028145533462"
        ],
        [
          "0.00000000171369029434172282964568514433378",
          "0.00000001212831580079593219117615710401612"
        ],
        [
          "-0.00000000772087303344008464442050305152302",
          "-0.000000003119482094241469656882866551145646"
        ],
        [
          "0.00000000685611026208888703968369826377625",
          "-0.00000000242414805036717480384455545819773"
        ],
        [
          "-0.00000000328453885124994727920897977141434",
          "0.00000000336341548759989672942555258640676"
        ],
        [
          "0.000000000338569082661326509923210377822992",
          "-0.000000001899014066293179142341302382875384"
        ],
        [
          "0.000000000881435707650111041203448392981634",
          "0.000000000378990579520450955147350543066233"
        ],
        [
          "-0.000000000862230833736371730574598809123268",
          "0.000000000270914735888381567912782229034186"
        ],
        [
          "0.000000000453387067974945489380787246026356",
          "-0.000000000274990987410313345103158236103836"
        ],
        [
          "-0.0000000001465331390380639888898901986269778",
          "0.000000000113762225329854372271147940120946"
        ],
        [
          "0.00000000002434460688294602578177345954387026",
          "-0.0000000000211177316606564203180655283409072"
        ]
      ]
    },
    "minus": {
      "current_control": [
        "-0.2",
        "0.6320833699112625",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "1.8",
        "1.8"
      ],
      "new_control": [
        "-0.1999999999999998",
        "0.5565915618571977",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "-0.2",
        "1.8",
        "1.8"
      ],
      "eta": [
        "0.0000000000000002",
        "-0.0754918080540648",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0"
      ],
      "current_coeffs": [
        [
          "0.03523589232729328",
          "-0.02580729831465122"
        ],
        [
          "0.05368472082309479",
          "0.5538828732915198"
        ],
        [
          "-0.22452021048177548",
          "0.011969078574721365"
        ],
        [
          "-0.08466367368156712",
          "0.9438296779726213"
        ],
        [
          "-1.7084923059186379",
          "-0.07345095401111479"
        ],
        [
          "-0.028815538385852622",
          "-1.7811271964897748"
        ],
        [
          "1.4272032970390516",
          "-0.018761957496111755"
        ],
        [
          "0.0001460573017751484",
          "0.8752001534238601"
        ],
        [
          "-0.3226735133540002",
          "0.10653043582202579"
        ],
        [
          "-0.17589678304150758",
          "0.13347743444247795"
        ],
        [
          "-0.3760308333163782",
          "-0.026942562866666322"
        ],
        [
          "-0.21390973051589607",
          "-0.272143050595013"
        ],
        [
          "-0.046157654610902085",
          "-0.26501998371689206"
        ],
        [
          "0.07376457940454441",
          "-0.2521174830125867"
        ],
        [
          "0.1921889357798936",
          "-0.15063750088520017"
        ],
        [
          "0.20735935474982384",
          "-0.020367579116486338"
        ],
        [
          "0.17354312406698238",
          "0.07280765651136958"
        ],
        [
          "0.10544498837838909",
          "0.13734652982502116"
        ],
        [
          "0.022478170426058142",
          "0.1495072114831621"
        ],
        [
          "-0.04183983213590809",
          "0.12317028235432739"
        ],
        [
          "-0.08187297485665818",
          "0.07634884280684251"
        ],
        [
          "-0.09246696714184106",
          "0.022669780205410467"
        ],
        [
          "-0.07868433432563327",
          "-0.021284119671754587"
        ],
        [
          "-0.05133104340069103",
          "-0.048890151341455856"
        ],
        [
          "-0.019617109359041197",
          "-0.058301948388743086"
        ],
        [
          "0.007648496592863115",
          "-0.05217112812696335"
        ],
        [
          "0.025667853495301058",
          "-0.036529511560680475"
        ],
        [
          "0.033133881300354134",
          "-0.017355404842325308"
        ],
        [
          "0.031305218392351855",
          "0.00009648849732600086"
        ],
        [
          "0.02331568173388262",
          "0.01251943461857715"
        ],
        [
          "0.012645296891124497",
          "0.018728509767612138"
        ],
        [
          "0.0023653183230352235",
          "0.0191778509716581"
        ],
        [
          "-0.005430835866736339",
          "0.015471286137405572"
        ],
        [
          "-0.009824219332552956",
          "0.009613620758253028"
        ],
        [
          "-0.010880619365600051",
          "0.003471283744494402"
        ],
        [
          "-0.009363580887639755",
          "-0.0015793545740663277"
        ],
        [
          "-0.006352633763319081",
          "-0.0048099865163798465"
        ],
        [
          "-0.002917611066268063",
          "-0.0060896660812167994"
        ],
        [
          "0.00010086383110006344",
          "-0.005735774279966266"
        ],
        [
          "0.0022026322351847006",
          "-0.004310844118244847"
        ],
        [
          "0.0032278727030330347",
          "-0.002429389202077223"
        ],
        [
          "0.003287861956487779",
          "-0.0006153452550199935"
        ],
        [
          "0.0026598623797847725",
          "0.0007799434055564588"
        ],
        [
          "0.0016788711191924705",
          "0.0015975420555492175"
        ],
        [
          "0.0006512478900455586",
          "0.0018450575485624524"
        ],
        [
          "-0.00019978435114278788",
          "0.0016444286269551326"
        ],
        [
          "-0.000754628850366276",
          "0.0011719272598637242"
        ],
        [
          "-0.0009902107462224916",
          "0.0006056077239483728"
        ],
        [
          "-0.0009553362623161148",
          "0.00008843051657204047"
        ],
        [
          "-0.0007388249519808223",
          "-0.0002901087480157619"
        ],
        [
          "-0.0004392829242231302",
          "-0.0004957933047294368"
        ],
        [
          "-0.00014213135313914858",
          "-0.000539729401241882"
        ],
        [
          "0.00009365540489640263",
          "-0.0004622351912304163"
        ],
        [
          "0.00023938264376205235",
          "-0.00031577005867055127"
        ],
        [
          "0.0002931795554803664",
          "-0.00015065250905363446"
        ],
        [
          "0.0002721863808379279",
          "-0.00000559289606437337"
        ],
        [
          "0.0002033070759502452",
          "0.00009652705010396889"
        ],
        [
          "0.00011483278400957352",
          "0.00014839874492839027"
        ],
        [
          "0.000030352386794132232",
          "0.00015498375951059523"
        ],
        [
          "-0.00003452811627309525",
          "0.0001287658632187604"
        ],
        [
          "-0.00007286373700422053",
          "0.00008495551803022701"
        ],
        [
          "-0.00008510982197449278",
          "0.00003762108139932218"
        ],
        [
          "-0.00007677037946337007",
          "-0.000002764604943438349"
        ],
        [
          "-0.00005576045451943436",
          "-0.00003030809190584009"
        ],
        [
          "-0.00003009640782673902",
          "-0.000043465572913416474"
        ],
        [
          "-0.000006273740688388843",
          "-0.00004401856606319092"
        ],
        [
          "0.000011555728317341919",
          "-0.000035703309926158766"
        ],
        [
          "0.000021689078335284675",
          "-0.000022872814710600775"
        ],
        [
          "0.000024459247603861406",
          "-0.000009447289182145982"
        ],
        [
          "0.000021544929978657656",
          "0.0000017274543367392716"
        ],
        [
          "0.000015225609414169177",
          "0.00000911191912374131"
        ],
        [
          "0.000007746706769911222",
          "0.000012375359911567493"
        ],
        [
          "0.0000008873740591229765",
          "0.000012089690768641095"
        ],
        [
          "-0.000004245206663513506",
          "0.00000933998953197624"
        ],
        [
          "-0.000007223664890883255",
          "0.000005354724070720397"
        ],
        [
          "-0.00000816995716416364",
          "0.0000012230371051378688"
        ],
        [
          "-0.000007555766253925429",
          "-0.0000022718255810152385"
        ],
        [
          "-0.000005995873570497322",
          "-0.000004706192817037241"
        ],
        [
          "-0.000004079046707964235",
          "-0.00000598174474573523"
        ],
        [
          "-0.0000022595594443483743",
          "-0.000006238363691771401"
        ],
        [
          "-0.0000008126145794680348",
          "-0.000005748781860298666"
        ],
        [
          "0.00000015769589724572154",
          "-0.000004822401279989979"
        ],
        [
          "0.000000677079094318239",
          "-0.0000037348855224744446"
        ],
        [
          "0.0000008467991108303854",
          "-0.0000026892288680641582"
        ],
        [
          "0.0000007931589758740988",
          "-0.000001805373604487874"
        ],
        [
          "0.000000630885396952504",
          "-0.0000011302711408702757"
        ],
        [
          "0.00000044374479253308034",
          "-0.0000006586496007733964"
        ],
        [
          "0.00000028030562766442177",
          "-0.0000003559063805230346"
        ],
        [
          "0.00000015973921189141233",
          "-0.00000017730115570412273"
        ],
        [
          "0.00000008195945965931407",
          "-0.00000008076789327958278"
        ],
        [
          "0.000000037586458475294205",
          "-0.000000033268445662784"
        ],
        [
          "0.00000001520912078219288",
          "-0.000000012198412426803822"
        ],
        [
          "0.000000005320597501987715",
          "-0.000000003893391090440635"
        ],
        [
          "0.0000000015580572934157704",
          "-0.0000000010457359291704404"
        ],
        [
          "0.00000000036172022379794934",
          "-0.00000000022357847548774438"
        ],
        [
          "0.00000000005995414022594846",
          "-0.00000000003422888034571447"
        ],
        [
          "0.000000000005400727335253408",
          "-0.0000000000028579846732814113"
        ]
      ],
      "new_coeffs": [
        [
          "0.04032674959867924",
          "-0.023412815601861085"
        ],
        [
          "0.039582255477574574",
          "0.5500401349929281"
        ],
        [
          "-0.20645022962196397",
          "0.00938813086663786"
        ],
        [
          "-0.09571076688353951",
          "0.9580245749156809"
        ],
        [
          "-1.7158025902518412",
          "-0.09267714751317978"
        ],
        [
          "-0.004686396480311794",
          "-1.7724491356291363"
        ],
        [
          "1.4020355194523582",
          "-0.00889041264823405"
        ],
        [
          "0.011172824247604489",
          "0.8538568271026391"
        ],
        [
          "-0.3160201854258843",
          "0.12421545307943328"
        ],
        [
          "-0.18870314454085582",
          "0.13008395946086576"
        ],
        [
          "-0.3688976860334353",
          "-0.031552960459654764"
        ],
        [
          "-0.21618402997653896",
          "-0.2660879649378695"
        ],
        [
          "-0.04867257112072779",
          "-0.2694659737176861"
        ],
        [
          "0.07651929133086122",
          "-0.2518147735784489"
        ],
        [
          "0.19075452073153856",
          "-0.15023532182375499"
        ],
        [
          "0.20821275748716486",
          "-0.021729414629938087"
        ],
        [
          "0.1741976757354553",
          "0.07361504485210708"
        ],
        [
          "0.10527021162814551",
          "0.1372469033215885"
        ],
        [
          "0.022967419925015727",
          "0.14969861106348697"
        ],
        [
          "-0.041968409443356045",
          "0.12358955718544412"
        ],
        [
          "-0.08196424736128895",
          "0.07638739941258782"
        ],
        [
          "-0.09254443122644325",
          "0.022841942245216688"
        ],
        [
          "-0.07888950998900632",
          "-0.021277301913651247"
        ],
        [
          "-0.051415021757428195",
          "-0.04895548972620886"
        ],
        [
          "-0.019697314240691165",
          "-0.05835957460722615"
        ],
        [
          "0.007619151456592614",
          "-0.05227443164514897"
        ],
        [
          "0.025691294290409398",
          "-0.03659868511116106"
        ],
        [
          "0.03316633642254637",
          "-0.017403742721164555"
        ],
        [
          "0.031355589126083994",
          "0.00007266278885514533"
        ],
        [
          "0.023359047870149408",
          "0.012525392076393013"
        ],
        [
          "0.012676001897905208",
          "0.018746741523911113"
        ],
        [
          "0.0023830382272617356",
          "0.01920510562410778"
        ],
        [
          "-0.0054286570458868515",
          "0.015498006587334584"
        ],
        [
          "-0.009831472809726502",
          "0.009633966198231248"
        ],
        [
          "-0.01089365767560271",
          "0.0034839925276330223"
        ],
        [
          "-0.009378002181931201",
          "-0.0015753358163694605"
        ],
        [
          "-0.006364737395163026",
          "-0.004812464716729898"
        ],
        [
          "-0.002925935925308526",
          "-0.0060962183522936045"
        ],
        [
          "0.00009703454407206378",
          "-0.005743920082180116"
        ],
        [
          "0.0022026528333305337",
          "-0.004318336316197556"
        ],
        [
          "0.003230541936760092",
          "-0.002434991517538135"
        ],
        [
          "0.003291868630865928",
          "-0.0006184770258917088"
        ],
        [
          "0.0026639565822055575",
          "0.0007791554251299545"
        ],
        [
          "0.0016822166951106288",
          "0.0015985255858986653"
        ],
        [
          "0.0006533988272363815",
          "0.0018470846169196342"
        ],
        [
          "-0.00019889662085299312",
          "0.0016467666207004876"
        ],
        [
          "-0.0007547900772996753",
          "0.0011740163103903713"
        ],
        [
          "-0.0009910697296084238",
          "0.000607108432825021"
        ],
        [
          "-0.0009565058055880314",
          "0.00008922345756450016"
        ],
        [
          "-0.0007399764159676889",
          "-0.00028996237869606393"
        ],
        [
          "-0.00044019290945915485",
          "-0.0004961243516485146"
        ],
        [
          "-0.00014269253082178047",
          "-0.0005403251454771434"
        ],
        [
          "0.00009344703781110058",
          "-0.00046289603489188373"
        ],
        [
          "0.00023946004400026487",
          "-0.0003163454317980107"
        ],
        [
          "0.000293439407431874",
          "-0.00015105515171205612"
        ],
        [
          "0.0002725208297349024",
          "-0.000005797223308955888"
        ],
        [
          "0.00020362667457587776",
          "0.00009649898029758155"
        ],
        [
          "0.00011507832581628808",
          "0.0001484960302436671"
        ],
        [
          "0.000030497367959926295",
          "0.00015514538185219307"
        ],
        [
          "-0.00003448242284479982",
          "0.0001289358263130957"
        ],
        [
          "-0.00007289713467407834",
          "0.00008509240702174955"
        ],
        [
          "-0.00008519300145588447",
          "0.00003770217560567869"
        ],
        [
          "-0.00007687350436751281",
          "-0.000002743788420086626"
        ],
        [
          "-0.000055859126776183574",
          "-0.000030337250874391822"
        ],
        [
          "-0.000030174678487663272",
          "-0.00004352447462764724"
        ],
        [
          "-0.000006324462151360165",
          "-0.00004408204993869734"
        ],
        [
          "0.000011532463585045091",
          "-0.000035745578368632376"
        ],
        [
          "0.000021688504717009028",
          "-0.00002287063294640373"
        ],
        [
          "0.000024474674240784762",
          "-0.000009382049640830481"
        ],
        [
          "0.00002157003269524719",
          "0.0000018686351835087185"
        ],
        [
          "0.00001525589811194732",
          "0.000009335811439928655"
        ],
        [
          "0.0000077800583723176",
          "0.000012682690850843005"
        ],
        [
          "0.0000009237385181673083",
          "0.000012475485727724477"
        ],
        [
          "-0.000004204663135013223",
          "0.00000979408337238598"
        ],
        [
          "-0.00000717763769826374",
          "0.000005862429468660817"
        ],
        [
          "-0.000008117961267503643",
          "0.0000017660232568956664"
        ],
        [
          "-0.000007498709995948663",
          "-0.0000017143656650339623"
        ],
        [
          "-0.000005936118485461904",
          "-0.000004156042282990981"
        ],
        [
          "-0.000004019981980566275",
          "-0.000005459878099927232"
        ],
        [
          "-0.0000022048600173339414",
          "-0.000005763050669910494"
        ],
        [
          "-0.0000007654322084954304",
          "-0.000005333864983620114"
        ],
        [
          "0.00000019536205533404313",
          "-0.0000044760762088426965"
        ],
        [
          "0.0000007046670798420925",
          "-0.0000034592546977357192"
        ],
        [
          "0.0000008650856177168097",
          "-0.0000024807411622993616"
        ],
        [
          "0.0000008038632358849709",
          "-0.0000016560526058277827"
        ],
        [
          "0.0000006361386919114619",
          "-0.0000010294440542074432"
        ],
        [
          "0.00000044559828467906535",
          "-0.0000005947854057991774"
        ],
        [
          "0.000000280398649661584",
          "-0.0000003181886477288652"
        ],
        [
          "0.00000015916985884107312",
          "-0.00000015668301357973918"
        ],
        [
          "0.00000008132527505131871",
          "-0.00000007043138212370912"
        ],
        [
          "0.000000037121535031324086",
          "-0.000000028572020064417285"
        ],
        [
          "0.000000014940897096993443",
          "-0.000000010294951479087225"
        ],
        [
          "0.000000005194286189650081",
          "-0.0000000032203091712486786"
        ],
        [
          "0.0000000015098450760074826",
          "-0.0000000008448397442639228"
        ],
        [
          "0.00000000034738616696489543",
          "-0.00000000017562992927467057"
        ],
        [
          "0.00000000005693149236458086",
          "-0.000000000025968741081300066"
        ],
        [
          "0.000000000005054731920027119",
          "-0.000000000002071264323476794"
        ]
      ],
      "selected_derivative_coeffs": [
        [
          "0.005164043263914336545214068217024",
          "0.002258927082660409999908987187324"
        ],
        [
          "-0.014232569481759787143815854139192",
          "-0.00350869190841717823935228084857"
        ],
        [
          "0.01808418738609873004059670956904",
          "-0.00292585636145101321470595680854"
        ],
        [
          "-0.01086635507593068082062541652056",
          "0.01434474954270140008387170943506"
        ],
        [
          "-0.007600041602446780982811797007334",
          "-0.0190816237016810991038266907317"
        ],
        [
          "0.0243633727988245690216029037938952",
          "0.00830296375388394886707461180114"
        ],
        [
          "-0.025235290922642455132499890655364",
          "0.010314756195434367283098758612204"
        ],
        [
          "0.010908994900103252422833562217278",
          "-0.0217068239556733841251723460038088"
        ],
        [
          "0.00691482994710339956527914319366",
          "0.017869587877813387952660664441406"
        ],
        [
          "-0.01310442165419193117985212552431",
          "-0.003352893243174317382591429085194"
        ],
        [
          "0.007340305091812047188119795635724",
          "-0.0048262444646941991364093555757108"
        ],
        [
          "-0.0023116939727649390075462449620204",
          "0.006334115978650989473500111516609628"
        ],
        [
          "-0.0026389736901274430402358208343634",
          "-0.00464456274725124724752250443038"
        ],
        [
          "0.00292662655583239399586697189923834",
          "0.0003511253699025808755098847010576"
        ],
        [
          "-0.0015598590939961093432462700567452",
          "0.000466023595631685530320038492328"
        ],
        [
          "0.0008917987586652380108477360282164",
          "-0.0014681417110080526886442171283164"
        ],
        [
          "0.00068547701948368951208659367414492",
          "0.000884608303055383319686757320338"
        ],
        [
          "-0.00022564155625030372742315383679366",
          "-0.00012889647159198764805538821988872"
        ],
        [
          "0.00053185751308520757121399764353608",
          "0.00018277056134638901549798006802352"
        ],
        [
          "-0.0001454815494706271635123925369405",
          "0.000444684431400813949100454994633052"
        ],
        [
          "-0.00009280325794987518774047995027942",
          "0.00001803502178384091633147119037186"
        ],
        [
          "-0.0000672860442679061590969006051553",
          "0.00018383172067672894975856445993478"
        ],
        [
          "-0.00021592669711234242111220590699606",
          "0.00000612395605371357857902242990506"
        ],
        [
          "-0.000078756755889284728169400466796312",
          "-0.00006908540123043697525810041646135"
        ],
        [
          "-0.00008204672024218031751988260065092",
          "-0.0000531150024180145629764959105436"
        ],
        [
          "-0.000030999189539706972063146621403608",
          "-0.00010663563171874668067279775322078"
        ],
        [
          "0.0000252668938998367930703562794717",
          "-0.000068467854024991293933628163411594"
        ],
        [
          "0.000031013058754167143941952749205526",
          "-0.000048361981258425208356118512818036"
        ],
        [
          "0.0000511378292452700739086978057709",
          "-0.000024817357167465001379759614222904"
        ],
        [
          "0.000043555993044822140707904253768494",
          "0.000006520175239289789373506293155802"
        ],
        [
          "0.000030608230757709432509411781181996",
          "0.00001787138943749023044171433491799"
        ],
        [
          "0.0000181553819231087226068841511014386",
          "0.000027386577827962610161428442276006"
        ],
        [
          "0.0000020868738685624203550203706977892",
          "0.000026908286557905941561593347889014"
        ],
        [
          "-0.000007172283927404294848854668078406",
          "0.000020334882031692180804398070862892"
        ],
        [
          "-0.000013038100511794559679643104236268",
          "0.0000128813679856860439296746501015046"
        ],
        [
          "-0.000014514903861211255414938357724314",
          "0.000004040636788129502656200933862976"
        ],
        [
          "-0.000012124344992426752352524108255974",
          "-0.0000024545911338327578091420523252064"
        ],
        [
          "-0.000008396963608612959588439336324832",
          "-0.0000065417078597680490994885988986332"
        ],
        [
          "-0.0000038642976392642136992256982326158",
          "-0.000008184913225557876127750847497385"
        ],
        [
          "0.00000000457689904801396393797077405616",
          "-0.0000075144026242539356829697343614"
        ],
        [
          "0.000002659045923246808132474177570986",
          "-0.0000056364646202831149610952693361586"
        ],
        [
          "0.0000040194639296327218248760465475454",
          "-0.00000315696749463176192224427958421392"
        ],
        [
          "0.0000041075706273381518982632478776372",
          "-0.000000800425414128876756443977555707"
        ],
        [
          "0.0000033625494504065348538259185899154",
          "0.0000009765611596723845712849702837094"
        ],
        [
          "0.0000021663378963341226915961297182466",
          "0.0000020306702008351188026339369337944"
        ],
        [
          "0.00000089706892408154531199225328463074",
          "0.0000023450895649217490598307754740578"
        ],
        [
          "-0.00000015581546441795654594425586148872",
          "0.0000020978678823728463619147781472532"
        ],
        [
          "-0.0000008588323664816957034854336171828",
          "0.0000015092434342018054660365110483986"
        ],
        [
          "-0.0000011725283741567239025518445882232",
          "0.000000798599621306846380509330549381404"
        ],
        [
          "-0.0000011559974868843436359329584522845",
          "0.00000014934074232879202087321878693522"
        ],
        [
          "-0.00000091495646440525841882742488472126",
          "-0.0000003310264122274686728650243568978"
        ],
        [
          "-0.00000056518076799150052949190375880934",
          "-0.0000005978666496856528797788052262337"
        ],
        [
          "-0.00000021100730063671184763532430096054",
          "-0.0000006640070380062075850207453445908"
        ],
        [
          "0.00000007636937333722781685033673266824",
          "-0.00000057861993278973185435461528690954"
        ],
        [
          "0.00000026031444728497783596736670296136",
          "-0.00000040485220689909881566506673666464"
        ],
        [
          "0.0000003360665121436316283080555526844",
          "-0.000000204607443823571615732504112111012"
        ],
        [
          "0.00000032209538320685505416440220887856",
          "-0.00000002554136456303378383200713919506"
        ],
        [
          "0.0000002486646583171233813996196595678",
          "0.0000001035130888588822618615640939184"
        ],
        [
          "0.00000014864747332118155694055536581176",
          "0.00000017242966657981155234139905346838"
        ],
        [
          "0.0000000499748473144594922504631187467",
          "0.00000018618114181418790319204438151908"
        ],
        [
          "-0.0000000283103091477315761736763264273",
          "0.00000015900716815860158990174719385954"
        ],
        [
          "-0.00000007701655913664400681876562188682",
          "0.00000010885196942996337718738255003564"
        ],
        [
          "-0.00000009563498423423289838794946641602",
          "0.000000052648640623569559531716563308076"
        ],
        [
          "-0.00000008970645506722772639484998169264",
          "0.000000003295091231883193973970921377904"
        ],
        [
          "-0.000000067886281036498104639377690524176",
          "-0.000000031609290254177427082152890892774"
        ],
        [
          "-0.0000000392905378572494595386514170377488",
          "-0.000000049634072491221301786891013603014"
        ],
        [
          "-0.000000011581290023791973071135027828526",
          "-0.00000005238229537385691432048128492482"
        ],
        [
          "0.000000010042944481400950853572259179168",
          "-0.000000043928074180999143520762646513086"
        ],
        [
          "0.000000023063068094334169058986819764654",
          "-0.00000002925268651531551821400366161498"
        ],
        [
          "0.00000002725435577867931764392374424966",
          "-0.0000000129850420211587237386714923264482"
        ],
        [
          "0.000000023982438236894439845721713916748",
          "0.000000001391037994324859378579708493852"
        ],
        [
          "0.0000000154298888920788140976148899020028",
          "0.00000001185852162558516964816455632288"
        ],
        [
          "0.0000000039358500533753382875660886386452",
          "0.00000001779604826897127142693772072998"
        ],
        [
          "-0.000000008448014307860495335478300911472",
          "0.00000001965092529249354893868720300485"
        ],
        [
          "-0.00000002017021017272129658665221293492",
          "0.000000018501487322289226009332396130864"
        ],
        [
          "-0.000000030203584045294286724498616766644",
          "0.00000001563038648747021934356099174366"
        ],
        [
          "-0.00000003795684046587740868126956692712",
          "0.00000001219337147838258361056209554784"
        ],
        [
          "-0.00000004315181486793344540810588163092",
          "0.000000009022387821884745129235514141734"
        ],
        [
          "-0.00000004572335562729955786239790955914",
          "0.000000006563079660367213995431299938298"
        ],
        [
          "-0.00000004576682495365786007922129622236",
          "0.000000004918556175503457129008896549124"
        ],
        [
          "-0.0000000435264995674790322550433040432",
          "0.00000000395631088655124802832119751988"
        ],
        [
          "-0.0000000393983074976758835108629722725",
          "0.00000000343371403596876596785922956069"
        ],
        [
          "-0.00000003391697869882033257495571384646",
          "0.000000003106008252176771149860905672292"
        ],
        [
          "-0.00000002770929139607188505917032912706",
          "0.000000002795453124539369472222865660902"
        ],
        [
          "-0.0000000214147565792429305487378510533",
          "0.0000000024163406602530693579566110130668"
        ],
        [
          "-0.000000015592958089992550381213566143452",
          "0.000000001963919687636284102382755339364"
        ],
        [
          "-0.0000000106452076491046643326839685515",
          "0.0000000014828478906403776373462890745596"
        ],
        [
          "-0.000000006773887913586966811708795912782",
          "0.0000000010318665836866330025427271313708"
        ],
        [
          "-0.0000000039889426786207962704939642308812",
          "0.0000000006571901228743418205386431106028"
        ],
        [
          "-0.000000002154283802477004988145729225321",
          "0.0000000003800969844392134945124393566672"
        ],
        [
          "-0.000000001054684862355337782127375999356",
          "0.00000000019760898187411855700224239806232"
        ],
        [
          "-0.0000000004608381947510999884310733156638",
          "0.0000000000910527222335467304344183171052"
        ],
        [
          "-0.00000000017582453372115609809148038229536",
          "0.0000000000364309306558795967856499378798"
        ],
        [
          "-0.00000000005668362919900650076639965581152",
          "0.000000000012266246754749188425382584268432"
        ],
        [
          "-0.00000000001463224414064960479023218196683",
          "0.000000000003298819138750296736150532869308"
        ],
        [
          "-0.000000000002728929456733150553107966632098",
          "0.000000000000641243368982118723206294060646"
        ],
        [
          "-0.0000000000002798397156704237876211012320282",
          "0.00000000000006902955208501858265584517577102"
        ]
      ]
    }
  }
}
```


# Complete packet component A1/MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json

```json
{
  "scope": "Exact outward whole-wall W+eta*d_r V bound for selected width-4 C089 departure; actual J error requires base V residual and physical reciprocal estimate",
  "dyadic_bits": 512,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "records": [
    {
      "side": "plus",
      "M": 96,
      "control": "exact decimal newbeta minus exact decimal beta",
      "eta_linf_upper": {
        "lo_num": "0",
        "hi_num": "26815615859885194199148049996411692254958731641184786755447122887443528060147093953603748596333806855380063716372972101707507765623893139892867298012168193",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 2.0
      },
      "cauchy_majorant": {
        "lo_num": "2747322842961576461101542350333009917200348034913155066222515132059473326098080280234583447992308856510177338275367944853023385251935781965020354618355492749020962",
        "hi_num": "2747322842961576461101542350333009917200348034913155078669484745856904269053369920892611108044270646846079967880944232638088605457297732553052695033184306850833816",
        "denominator_power_two": 512,
        "display_lo": 204904698.61417076,
        "display_hi": 204904698.61417076
      },
      "cauchy_tail": {
        "lo_num": "340417530840913546694648233411416729570977080327064305410484597817018203514504511842350023751128154116091405879773926131539678870816337595379709",
        "hi_num": "340417530840913546694648233411416729570977080327064306952773911661616458808998021998918575040435977889864888042650876669528591247282978691394376",
        "denominator_power_two": 512,
        "display_lo": 2.5389499358853882e-11,
        "display_hi": 2.5389499358853882e-11
      },
      "source_defect_sup_upper": {
        "lo_num": "0",
        "hi_num": "3580193963290486287702986562471656781597315625971954510725948884285078909314492818377734106929904983110697336027549260825834474443872752441417309",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 2.670230646200653e-10
      },
      "largest_cell": 0
    },
    {
      "side": "minus",
      "M": 96,
      "control": "exact decimal newbeta minus exact decimal beta",
      "eta_linf_upper": {
        "lo_num": "0",
        "hi_num": "1012179662672994445433159700620805827056215238202869824348742207073595020322146862184827851148748599073251768989473467552210555242692003488106068230346638",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 0.0754918080540648
      },
      "cauchy_majorant": {
        "lo_num": "12940089173367178447059632664939766020984190826499176168012939209948906863955296691876248536348899792416135408707747684079072713779152494354912593492447926321892376",
        "hi_num": "12940089173367178447059632664939766020984190826499176168780169765025685949665102951727868863866085893899094047920722198732577163688319069992196854313805923749839719",
        "denominator_power_two": 512,
        "display_lo": 965115941.4708724,
        "display_hi": 965115941.4708724
      },
      "cauchy_tail": {
        "lo_num": "1603391176448097153821170343178848310785584256115843479276597749107799596520117905088095327121958184732744285212616202092797104716831111426913701",
        "hi_num": "1603391176448097153821170343178848310785584256115843479371664381634828550564291800142863580214989699328604142279147568851853324139455798885130219",
        "denominator_power_two": 512,
        "display_lo": 1.195863771934986e-10,
        "display_hi": 1.195863771934986e-10
      },
      "source_defect_sup_upper": {
        "lo_num": "0",
        "hi_num": "1603446942402268318042294450200775147165824634687246533376369793486515894149454357063759752111307119604382494986732695369913264820591112143003853",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.195905364083727e-10
      },
      "largest_cell": 0
    }
  ],
  "input_sha256": {
    "results\\c018_original\\C018_NATIVE_LEAD_001\\phase_083\\tasks\\A1\\minimal_width4_interval_jets.py": "90d2b725037f23226ad78467f673924256b47f3ab0608ae52284cfa3d08654e7",
    "results\\c018_original\\C018_NATIVE_LEAD_001\\phase_083\\tasks\\A1\\MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  },
  "elapsed_seconds": 1029.9465820789337
}
```


# Complete packet component A1/MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json

```json
{
  "scope": "EXACT trial values including all angles and forward point; actual physical enclosures require certified field/source errors",
  "Rnorm": {
    "lo_num": "2434036353140325524585042854122597094414596170248856281652577370750100687174517552832609318404882420133565715066339252396622719258986061246380536399107526509",
    "hi_num": "2434036353140325524585042854122597094414596170248856281652577370750100688012566119787458791516550235716502957615011852522627551661724498573925220661652113691",
    "denominator_power_two": 512,
    "display_lo": 181.538724738485,
    "display_hi": 181.538724738485
  },
  "Jnorm": {
    "lo_num": "257018420065592234914702317930192168688606553413963957123409244389911007981133556096834773759601192097899318555082730602962016314353793091801119342301779120",
    "hi_num": "257018420065592234914702317930192168688606553413963957123409244389911008200563447479124323943721856276964530963394392604822839866086564103878668114144649954",
    "denominator_power_two": 512,
    "display_lo": 19.169309510439312,
    "display_hi": 19.169309510439312
  },
  "Cnorm": {
    "lo_num": "145731173631440284301316611142609042836012240673051817331828097841671253232726644750091521714171029593843944309636032446712528143789459655593061598649589022",
    "hi_num": "145731173631440284301316611142609042836012240673051817331828097841671253329475889597443245261147313605887651969755128697143803889753474057571415637439533263",
    "denominator_power_two": 512,
    "display_lo": 10.869127481009807,
    "display_hi": 10.869127481009807
  },
  "linear_residual_norm": {
    "lo_num": "2428238941411832107328925393668041297385074077364759816051289361427351560457924630049902598310372023593327293427985936674115218690104553060017626535650551117",
    "hi_num": "2428238941411832107328925393668041297385074077364759816051289361427351561517653845744653592453892297325519784578968619526215928239374737928636258372116412985",
    "denominator_power_two": 512,
    "display_lo": 181.1063340181834,
    "display_hi": 181.1063340181834
  },
  "nonlinear_remainder_norm": {
    "lo_num": "34019275493309393940216498022750838230733160957643650237135678683929248963319316681097806233823624134539639388285119486522923890265368083335444776983795910",
    "hi_num": "34019275493309393940216498022750838230733160957643650237135678683929260277821382507242923341887701658387072692767914395046427793483998440859887840917280776",
    "denominator_power_two": 512,
    "display_lo": 2.5372734805767045,
    "display_hi": 2.5372734805767045
  },
  "slope_Re_RJ": {
    "lo_num": "-3514634180518768412036689788579518980622126071184074236288324236289369214236043545477172312558199448350219836879865726672331774035337773631464380428622998391",
    "hi_num": "-3514634180518768412036689788579518980622126071184074236288324236289369159586323244348121340658410519813210417065558599620293457640024662341573187297149804384",
    "denominator_power_two": 512,
    "display_lo": -262.1333926383159,
    "display_hi": -262.1333926383159
  },
  "C_R_pairing": {
    "lo_num": "-1829177581085428966347170485236581824742395825604394672195232802299107717194004208044035644357960573151522069946337332415059553711299940018044288259197424646",
    "hi_num": "-1829177581085428966347170485236581824742395825604394672195232802299107689869144057479510158408066108883017360039183768889040395513643384373098691693454462846",
    "denominator_power_two": 512,
    "display_lo": -136.42629657607725,
    "display_hi": -136.42629657607725
  },
  "J_forward_real": {
    "lo_num": "-114894101962972248611758795585302442453186018790912094946918927946613209352371003601283636274619685712507264625246149075036109929114932780591581723549673227",
    "hi_num": "-114894101962972248611758795585302442453186018790912094946918927946613209349501351886633541903066155511854870401947402905732567027751493161557757701576167381",
    "denominator_power_two": 512,
    "display_lo": -8.569193604451055,
    "display_hi": -8.569193604451055
  },
  "J_forward_imag": {
    "lo_num": "130730363704784452364822446239873627093916704721300055014768066827973712742684044964225675945085010730268200693064107803878973013122094170459889655702694461",
    "hi_num": "130730363704784452364822446239873627093916704721300055014768066827973712745984446125454700286830263413886412849382694919823556997853805633374145850911572107",
    "denominator_power_two": 512,
    "display_lo": 9.75031596424011,
    "display_hi": 9.75031596424011
  },
  "C_forward_real": {
    "lo_num": "-52126127496724017804214622774119263492315239915706797961867631781755918379370513136163752318617268074248835902129854721355117335692786716884973319414253304",
    "hi_num": "-52126127496724017804214622774119263492315239915706797961867631781755918377935687278838705132840502973922638790480481636703345885011066907368061308427499470",
    "denominator_power_two": 512,
    "display_lo": -3.8877441986855183,
    "display_hi": -3.8877441986855183
  },
  "C_forward_imag": {
    "lo_num": "58704752061940637114612778969563848011164756804977912427600738069843905627620333770526536756506893197138754869037512242163674257494497303259644114375623748",
    "hi_num": "58704752061940637114612778969563848011164756804977912427600738069843905629270534351141048927379519538947860947196805800135966249860353034716772211980063096",
    "denominator_power_two": 512,
    "display_lo": 4.378400434185812,
    "display_hi": 4.378400434185812
  },
  "eta_convention": "exact decimal endpoint minus exact decimal start",
  "input_hashes": {
    "minimal_width4_angular_arithmetic.py": "c03aadec25bdc3f32d6ecd55c58671deee80098903c129df53c8915858c897f7",
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  }
}
```


# Complete packet component A1/MINIMAL_WIDTH4_ENDPOINT_NORMS.json

```json
{
  "scope": "Exact all-angle endpoint trial norms from the minimal selected width-4 fixture, physical error separate.",
  "records": [
    {
      "case": 0,
      "trial_f_norm": {
        "lo_num": "2434036353140325524585042854122597094414596170248856281652577370750100687174517552832609318404882420133565715066339252396622719258986061246380536399107526509",
        "hi_num": "2434036353140325524585042854122597094414596170248856281652577370750100688012566119787458791516550235716502957615011852522627551661724498573925220661652113691",
        "denominator_power_two": 512,
        "display_lo": 181.538724738485,
        "display_hi": 181.538724738485
      }
    },
    {
      "case": 1,
      "trial_f_norm": {
        "lo_num": "2416319560015745334534174353366937920427418901757917679888466889239874867906796131385286312474083266937386595927212005476763599260702889686289740442520262605",
        "hi_num": "2416319560015745334534174353366937920427418901757917679888466889239874868923772887606865292657566511932583489342365568032056985220236128906836301035937661782",
        "denominator_power_two": 512,
        "display_lo": 180.21734594061195,
        "display_hi": 180.21734594061195
      }
    }
  ],
  "input_hashes": {
    "minimal_width4_angular_arithmetic.py": "c03aadec25bdc3f32d6ecd55c58671deee80098903c129df53c8915858c897f7",
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  }
}
```


# Complete packet component A1/MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json

```json
{
  "scope": "AUTHOR exact complete-PDE selected width-4 departure enclosures from PROOF.md \u00a7\u00a73\u20134; independent review required",
  "normalization": "f=4pi FF1 at normalized k1; norms and point errors divide by original k",
  "side_errors": [
    {
      "side": "plus",
      "B_source_over_sqrtA_upper": {
        "lo_num": "2690329006965495832797978295293280656251481731989771176828982628097739186269535857433594373887972687657347250596476314609902979729253452102377644847",
        "hi_num": "2690329006965495832797978295293280656251481731989771176828982628097739186269535857433594373887972687657347250596476314609902979729253452102377644850",
        "denominator_power_two": 512,
        "display_lo": 2.0065390412980162e-07,
        "display_hi": 2.0065390412980162e-07
      },
      "current_far_error_upper": {
        "lo_num": "1949005231646067391004140191559603322860932414747867163481832811847304099099612077822495033367965407821431646200137823117917798175688416903254931827",
        "hi_num": "1949005231646067391004140191559603322860932414747867163481832811847304099099612077822495033367965407821431646200137823117917798175688416903254931828",
        "denominator_power_two": 512,
        "display_lo": 1.4536345104508158e-07,
        "display_hi": 1.4536345104508158e-07
      },
      "new_far_error_upper": {
        "lo_num": "1364397441433312947077957459033242398730415568598009205084530511802490455574787758079478633891552645871527346242672150831440201454831638601068383182546",
        "hi_num": "1364397441433312947077957459033242398730415568598009205084530511802490455574787758079478633891552645871527346242672150831440201454831638601068383182547",
        "denominator_power_two": 512,
        "display_lo": 0.00010176141010987426,
        "display_hi": 0.00010176141010987426
      },
      "jacobian_far_error_upper": {
        "lo_num": "13158309717083599839324674227680516185379623316190674000454659898296282383869455835864550070805302700656000607313668747716530144841796781842820018023082",
        "hi_num": "13158309717083599839324674227680516185379623316190674000454659898296282383869455835864550070805302700656000607313668747716530144841796781842820018027633",
        "denominator_power_two": 512,
        "display_lo": 0.0009813915731667208,
        "display_hi": 0.0009813915731667208
      },
      "jacobian_point_error_upper": {
        "lo_num": "3711890639736895521315000706832000904562386104436145917409446163496516796609381479215519880082959039510064975048823508391762887940148120139927935683890",
        "hi_num": "3711890639736895521315000706832000904562386104436145917409446163496516796609381479215519880082959039510064975048823508391762887940148120139927935685175",
        "denominator_power_two": 512,
        "display_lo": 0.0002768454514811048,
        "display_hi": 0.0002768454514811048
      }
    },
    {
      "side": "minus",
      "B_source_over_sqrtA_upper": {
        "lo_num": "1640519604697271087319141463013456419219556810357217267049850025481865616657264585201763066416605532862014931321306917396049218809220278607036668234",
        "hi_num": "1640519604697271087319141463013456419219556810357217267049850025481865616657264585201763066416605532862014931321306917396049218809220278607036668235",
        "denominator_power_two": 512,
        "display_lo": 1.223555418804612e-07,
        "display_hi": 1.223555418804612e-07
      },
      "current_far_error_upper": {
        "lo_num": "117868180734811353426554380979356469657118640588810629945397033592114700192566834837336667351013220728010922497711418560597030238663202241681329096122",
        "hi_num": "117868180734811353426554380979356469657118640588810629945397033592114700192566834837336667351013220728010922497711418560597030238663202241681329096123",
        "denominator_power_two": 512,
        "display_lo": 8.79101053286911e-06,
        "display_hi": 8.79101053286911e-06
      },
      "new_far_error_upper": {
        "lo_num": "112597402082269902892747927952062921663397948627637388069268086857937106220217697491668962373560462296748718739568628632067494093444876168750123259819",
        "hi_num": "112597402082269902892747927952062921663397948627637388069268086857937106220217697491668962373560462296748718739568628632067494093444876168750123259820",
        "denominator_power_two": 512,
        "display_lo": 8.397897901775206e-06,
        "display_hi": 8.397897901775206e-06
      },
      "jacobian_far_error_upper": {
        "lo_num": "62769788693961465691305445597265076905298851151090946226033794509131209244772066771044588783183575977990524219487935326889640185324299489374068870606369",
        "hi_num": "62769788693961465691305445597265076905298851151090946226033794509131209244772066771044588783183575977990524219487935326889640185324299489374068870610924",
        "denominator_power_two": 512,
        "display_lo": 0.00468158471705003,
        "display_hi": 0.00468158471705003
      },
      "jacobian_point_error_upper": {
        "lo_num": "17707030471313390166983147995446316589081043297859001841049985808532136509245048051930891414234074809986641275466024054057954516522026816338317572612076",
        "hi_num": "17707030471313390166983147995446316589081043297859001841049985808532136509245048051930891414234074809986641275466024054057954516522026816338317572613361",
        "denominator_power_two": 512,
        "display_lo": 0.0013206506659279985,
        "display_hi": 0.0013206506659279985
      }
    }
  ],
  "R_current": {
    "lo_num": "2434036233323139558127622036564075923498523190269283278094080261871234283212513261166162403245720035752379579233985108485066335544038024407489877814523498558",
    "hi_num": "2434036472957511491042463671681118265330669150228429285211074479628967091974570411453905706675712620097689093447365996434183935376672535412815879246236141642",
    "denominator_power_two": 512,
    "display_lo": 181.53871580211103,
    "display_hi": 181.53873367485897
  },
  "R_updated": {
    "lo_num": "2416318083020901818951324382661550935122098507944400454241873735441276207479234336379830741326487001824278427651147023235984135753007341409774970624013820238",
    "hi_num": "2416321037010588850117024324072324905732739295571434905535060043038473529351334682612320863805162777045691657618430550272836448727931677183351070854444104149",
    "denominator_power_two": 512,
    "display_lo": 180.21723578130394,
    "display_hi": 180.21745609991996
  },
  "strict_actual_decrease": true,
  "actual_ratio_upper": {
    "lo_num": "13310206775753960913381983909408414102144850787669324984018880637072304391916932770695604031390472061174133809306088099589597460838838880142195260935337502",
    "hi_num": "13310224358117282317802860090569513869701131221366652166145631412513246793239827815684142525908101421983037886672507006511830989190911296678004286531193187",
    "denominator_power_two": 512,
    "display_lo": 0.9927205733630274,
    "display_hi": 0.9927218847155925
  },
  "Jnorm": {
    "lo_num": "256942491967181189849171687810367223095515874939496675503182755935503580489504914574227864620747203219220672030255928998887410144023626995529902453413140563",
    "hi_num": "257094348164003279980232948050017114281697231888431238743635732844318435692192089001731233082575845155643177488221194208897446036416730200149885003033288511",
    "denominator_power_two": 512,
    "display_lo": 19.163646534149095,
    "display_hi": 19.174972486729526
  },
  "Cnorm": {
    "lo_num": "145693209582234761768551296082696570039466901435818176521714853614467539486912323988788067144744035154504621047222631644675225058624376607457453154205269743",
    "hi_num": "145769137680645806834081926202521515632557579910285458141941342068874967075290210358746699830574308045226975232168529499181106974918557105707024081883852542",
    "denominator_power_two": 512,
    "display_lo": 10.866295992864698,
    "display_hi": 10.871958969154914
  },
  "linear_residual_norm": {
    "lo_num": "2428162893496235095805973945989695180875910418910719530872565764094077729004291696860848774012355650333462511070804991158484228804826350124855751062177884609",
    "hi_num": "2428314989327429118851876841346387413894237735818800101230012958760625392971286778933707416751908670585384566936149565041846918124652940863798133845589079493",
    "denominator_power_two": 512,
    "display_lo": 181.1006621055192,
    "display_hi": 181.1120059308476
  },
  "finite_nonlinear_remainder_norm": {
    "lo_num": "33941750582868866834415079639017736416249108690086139411818927552056757082124588486588410788210985761566688755039191730112470497291616871658799485004687035",
    "hi_num": "34096800403749921046017916406483940045217213225201161062452429815801752159016110701752318787500340031360023326013842151456881186457749652536533132896389651",
    "denominator_power_two": 512,
    "display_lo": 2.5314914086044924,
    "display_hi": 2.5430555525489167
  },
  "slope_Re_RJ": {
    "lo_num": "-3528420368167372066754460910371723624970467232095775492833700517656133696141254367955781042867505403913145649730142739043879371070992614810526459915124522763",
    "hi_num": "-3500847992870164757318918666787314336273784910272372979742947954922604677681112421869512610349104564250284604215281587248745860604369821162511107810648280012",
    "denominator_power_two": 512,
    "display_lo": -263.1616134869914,
    "display_hi": -261.1051717896404
  },
  "strict_first_order_descent": true,
  "C_R_pairing": {
    "lo_num": "-1836070828811638248547022338434922578905313253531450596976341489311283461262672272331028790736807557214636657975299982690604492301287913327139322833372576800",
    "hi_num": "-1822284333359219684147318632038241070579478397677338747414124115286931945800475993192517012029219124819902772010221118613495456923655411064003657119279310692",
    "denominator_power_two": 512,
    "display_lo": -136.94041847894363,
    "display_hi": -135.91217467321084
  },
  "total_J_point_error": {
    "lo_num": "21418921111050285688298148702278317493643429402295147758459431972028653305854429531146411294317033849496706250514847562449717404462174936478245508298536",
    "hi_num": "21418921111050285688298148702278317493643429402295147758459431972028653305854429531146411294317033849496706250514847562449717404462174936478245508298536",
    "denominator_power_two": 512,
    "display_lo": 0.0015974961174091034,
    "display_hi": 0.0015974961174091034
  },
  "total_C_point_error": {
    "lo_num": "10709460555525142844149074351139158746821714701147573879229715986014326652927214765573205647158516924748353125257423781224858702231087468239122754149268",
    "hi_num": "10709460555525142844149074351139158746821714701147573879229715986014326652927214765573205647158516924748353125257423781224858702231087468239122754149268",
    "denominator_power_two": 512,
    "display_lo": 0.0007987480587045517,
    "display_hi": 0.0007987480587045517
  },
  "J_forward_real": {
    "lo_num": "-114915520884083298897447093734004720770679662220314390094677387378585238005676858030814782685914002746356761331496663922598559646519394955528059969057971763",
    "hi_num": "-114872683041861198326070497436600164135692375361509799799160468514641180696195497457102395491771838478005373695696888058170117310347030986621279456067868845",
    "denominator_power_two": 512,
    "display_lo": -8.570791100568465,
    "display_hi": -8.567596108333646
  },
  "J_forward_imag": {
    "lo_num": "130708944783673402079134148091171348776423061291897759867009607396001684089378190534694529533790693696418703986813592956316523295717631995523411410194395925",
    "hi_num": "130751782625895502650510744388575905411410348150702350162526526259945741399290300554985846698124580447735909555633209767386006715258267808310624096419870643",
    "denominator_power_two": 512,
    "display_lo": 9.748718468122702,
    "display_hi": 9.75191346035752
  },
  "C_forward_real": {
    "lo_num": "-52136836957279542947058771848470402651062061630407945535746861497741932706023440350929325524264426591173584255255112145136342194395017804353212442168402572",
    "hi_num": "-52115418036168492661370473699768124333568418201005650387988402065769904051282760064073131927193344456997890437355224212922121026308835819899822185673350202",
    "denominator_power_two": 512,
    "display_lo": -3.8885429467442227,
    "display_hi": -3.8869454506268135
  },
  "C_forward_imag": {
    "lo_num": "58694042601385111971768629895212708852417935090276764853721508353857891300967406555760963550859734680214006515912254818382449398792266215791404991621474480",
    "hi_num": "58715461522496162257456928043914987169911578519679060001479967785829919955923461565906622133026678055872609300322063223917191108562584122185011334734212364",
    "denominator_power_two": 512,
    "display_lo": 4.377601686127107,
    "display_hi": 4.379199182244516
  },
  "uniform_remainder_K": "NOT_ESTABLISHED; finite selected full-step remainder only",
  "input_hashes": {
    "A2\\TRACE_REFINED_P512_00.json": "35b14c175d7ea03463e01a2d6d52766c1d2fa1acf184e4ba362f03604cf011b7",
    "A2\\TRACE_LARGER_P512_01.json": "2463f9406f81a574048c830dfcf7399e243c76f0757367c81b59b425451a78b7",
    "A1\\MINIMAL_WIDTH4_ENDPOINT_NORMS.json": "c393c0c9ea5bab10dc2c933f8f5b5a5c31728fe29e1b8f94d9e1041294bb0304",
    "A1\\MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json": "e72755ba66740e94afab6eb37bc34ea4feee47d36859e568a44981b17eac69a0",
    "A1\\MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json": "b3633e9495da5972650c140f6c348f722fc4c2b9c0e0632fa4f8f08c4034dbaa"
  }
}
```


# Complete packet component A1/MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json

```json
{
  "scope": "Reused optical derivative identity consistency; no separate attainability theorem",
  "actual_L_M_C_enclosure": {
    "lo_num": "-11234027510689399810051471472047385321170009898880123656249587548172707777946082399341782067367910141096529649700692720566928360577125894501108443410291425",
    "hi_num": "-11022653441808628774562706047293575202490553519881882287175522669544752233879119540933213351902615682375247934196985817745508781211628891682688490170777282",
    "denominator_power_two": 512,
    "display_lo": -0.8378720495839842,
    "display_hi": -0.8221070513094544
  },
  "actual_ck_over2_slope_enclosure": {
    "lo_num": "-11171991502826604869079356789163947277994416542892946097816682771224430761328488830116074453127541610304632012237279081146186465860556943720261220698825875",
    "hi_num": "-11084689449672111141264399939772649856454529836194315542699796915885471251408338585727482775183847111127474684732853256560822836626445546608332569325303399",
    "denominator_power_two": 512,
    "display_lo": -0.8332451927415427,
    "display_hi": -0.8267339081519471
  },
  "trial_A4_defect": {
    "lo_num": "343712864789604797818305394191480162627848545684734696220826594014115192923931622922398322969202751103845450685684326222127067124847497938710",
    "hi_num": "343712864789604797818305394191480162627848545684734696221174317611360375637877417940499637359910321349953943886476372025577077672008945121849",
    "denominator_power_two": 512,
    "display_lo": 2.5635276592978188e-14,
    "display_hi": 2.5635276592978188e-14
  },
  "both_intervals_strictly_negative": true,
  "actual_C_is_from_same_real_geometry": true,
  "point_error_used_not_L2_embedding": true
}
```


# Complete packet component A1/MINIMAL_WIDTH4_ANGULAR_BOUNDS.json

```json
{
  "scope": "Actual complete J/C H2 and omitted global angular tails, including all physical feedback; f=4pi FF1, k-normalized1. All norms divide by original k.",
  "spectral_H2_convention": "sum_lm(1+l(l+1))^2|f_lm|^2",
  "proof": "H2 response constant5862 versus L2 constant16 applied to the same explicit trace-discrepancy bound, not an arbitrary L2-to-H2 implication; translation Taylor truncation of exp(plusminus2imu) has sup error<=8*2^(M+1)/(M+1)!, so degree96+M trial projection error is at most that factor times summed local polynomial L2 norms. Physical error tail uses its H2 norm divided by1+(L+1)(L+2).",
  "records": [
    {
      "quantity": "J",
      "trial_H2_norm": {
        "lo_num": "7449641685013375325799202078814196615846493266180703424790431527189319132706432158645232045984243001219824622233077352169920127582295056942956290939343235774",
        "hi_num": "7449641685013375325799202078814196615846493266180703424790431527189319205951930511890517845841735294893173563988799573071878004832782472383640540012760947238",
        "denominator_power_two": 512,
        "display_lo": 555.619660121822,
        "display_hi": 555.619660121822
      },
      "H2_error_upper": {
        "lo_num": "27818157055346635883784610150864441668597326082950303610479707483521247245443537845106335747630175425889120533419437692833835654714603521367087666574951320",
        "hi_num": "27818157055346635883784610150864441668597326082950303610479707483521247245443537845106335747630175425889120533419437692833835654714603521367087666574951321",
        "denominator_power_two": 512,
        "display_lo": 2.074772938328162,
        "display_hi": 2.074772938328162
      },
      "actual_H2_norm": {
        "lo_num": "7421823527958028689915417468663332174177895940097753121179951819705797885460988620800125710236612825793935501699657914477086291927580453421589203272768284453",
        "hi_num": "7477459842068721961682986688965061057515090592263653728400911234672840453197374049735624181589365470319062684522219010764711840487497075905007627679335898559",
        "denominator_power_two": 512,
        "display_lo": 553.5448871834939,
        "display_hi": 557.6944330601501
      },
      "tails": [
        {
          "global_angular_cutoff": 112,
          "trial_translation_tail_upper": {
            "lo_num": "970392771674012039169185748362512006410406575004001920446169192549335215238535938000717832118034419379926724881385376116537548814414440598231580595",
            "hi_num": "970392771674012039169185748362512006410406575004001920446169192549335215716927371686692157884181721943215587487350559397499269381610480712300929140",
            "denominator_power_two": 512,
            "display_lo": 7.237519934238547e-08,
            "display_hi": 7.237519934238547e-08
          },
          "actual_tail_upper": {
            "lo_num": "2160262254554382688883429851033190709522309349596839258497307729661481047195642001365799813355689828713342554483900068356310254440423785034954178687243",
            "hi_num": "2160262254554382688883429851033190709522309349596839258497307729661481047196120392799485787681455976015905843346506033539591216160990981075068248035789",
            "denominator_power_two": 512,
            "display_lo": 0.00016111971963217342,
            "display_hi": 0.00016111971963217342
          }
        },
        {
          "global_angular_cutoff": 128,
          "trial_translation_tail_upper": {
            "lo_num": "2605015499825189089730761875628480790399303876762834837935394237500380618950966515924306462867025178089835554990415746852590364719",
            "hi_num": "2605015499825189089730761875628480790399303876762834837935394237500380620235206399106581392230786937299703580625757628281146020507",
            "denominator_power_two": 512,
            "display_lo": 1.9429093207754072e-25,
            "display_hi": 1.9429093207754072e-25
          },
          "actual_tail_upper": {
            "lo_num": "1658705924235086511467908822718502767564319401965682956401854046201087397800402620109919183769041922683661503613868020517296540862640736023943262750083",
            "hi_num": "1658705924235086511467908822718502767564319401965682956401854046201087397800402620109919183770326162566843778543231782276506408888276077905371818405872",
            "denominator_power_two": 512,
            "display_lo": 0.0001237119395580563,
            "display_hi": 0.0001237119395580563
          }
        },
        {
          "global_angular_cutoff": 160,
          "trial_translation_tail_upper": {
            "lo_num": "11779466079925238575174254494195399857542052681134628745347878125083891959391036716329",
            "hi_num": "11779466079925238575174254494195399857542052681134628745347878125083891965198165366241",
            "denominator_power_two": 512,
            "display_lo": 8.785527165569764e-70,
            "display_hi": 8.785527165569764e-70
          },
          "actual_tail_upper": {
            "lo_num": "1066524443328859252531710698572420414392413682588287528676904784105681518966615337302557444603852089114495644423627351700293078244495137650725916391786",
            "hi_num": "1066524443328859252531710698572420414392413682588287528676904784105681518966615337302557444603852089114495644423627351700293078244495137656533045041699",
            "denominator_power_two": 512,
            "display_lo": 7.954502696500258e-05,
            "display_hi": 7.954502696500258e-05
          }
        }
      ]
    },
    {
      "quantity": "C",
      "trial_H2_norm": {
        "lo_num": "3518695597751601122799479046837627749001441886094045357627075748638074950246781360618190188894875350224778446786841705165069943772853233128631314365792766184",
        "hi_num": "3518695597751601122799479046837627749001441886094045357627075748638074989014891773506656743251945099165379136215092390800964460160385827602698322844424993511",
        "denominator_power_two": 512,
        "display_lo": 262.43630697405627,
        "display_hi": 262.43630697405627
      },
      "H2_error_upper": {
        "lo_num": "13909078527673317941892305075432220834298663041475151805239853741760623622721768922553167873815087712944560266709718846416917827357301760683543833287475477",
        "hi_num": "13909078527673317941892305075432220834298663041475151805239853741760623622721768922553167873815087712944560266709718846416917827357301760683543833287475844",
        "denominator_power_two": 512,
        "display_lo": 1.037386469164081,
        "display_hi": 1.037386469164081
      },
      "actual_H2_norm": {
        "lo_num": "3504786519223927804857586741762195528167143223052570205821835894896314326624059591695637021021060262511833886520131986318653025945495931367947770532505290340",
        "hi_num": "3532604676279274440741371351913059969835740549135520509432315602379835612637613542429209911125760186878323696481802109647381377987743129363381866677712469355",
        "denominator_power_two": 512,
        "display_lo": 261.39892050489215,
        "display_hi": 263.4736934432203
      },
      "tails": [
        {
          "global_angular_cutoff": 112,
          "trial_translation_tail_upper": {
            "lo_num": "485196385837006019584592874181256003205203287502000960223084596274667607619267969000358916059017209689963362440692688058268774407207220299115790297",
            "hi_num": "485196385837006019584592874181256003205203287502000960223084596274667607858463685843346078942090860971607793743675279698749634690805240356150464570",
            "denominator_power_two": 512,
            "display_lo": 3.618759967119273e-08,
            "display_hi": 3.618759967119273e-08
          },
          "actual_tail_upper": {
            "lo_num": "1080131127277191344441714925516595354761154674798419629248653864830740523597821000682899906677844914356671277241950034178155127220211892517477089343621",
            "hi_num": "1080131127277191344441714925516595354761154674798419629248653864830740523598060196399742893840727988007952921673253016769795608080495490537534124017895",
            "denominator_power_two": 512,
            "display_lo": 8.055985981608671e-05,
            "display_hi": 8.055985981608671e-05
          }
        },
        {
          "global_angular_cutoff": 128,
          "trial_translation_tail_upper": {
            "lo_num": "1302507749912594544865380937814240395199651938381417418967697118750190309475483257962153231433512589044917777495207873426295182359",
            "hi_num": "1302507749912594544865380937814240395199651938381417418967697118750190310117603199553290696115393468649851790312878814140573010254",
            "denominator_power_two": 512,
            "display_lo": 9.714546603877036e-26,
            "display_hi": 9.714546603877036e-26
          },
          "actual_tail_upper": {
            "lo_num": "829352962117543255733954411359251383782159700982841478200927023100543698900201310054959591884520961341830751806934010258648270431320368011971631375041",
            "hi_num": "829352962117543255733954411359251383782159700982841478200927023100543698900201310054959591885163081283421889271615891138253204444138038952685909202937",
            "denominator_power_two": 512,
            "display_lo": 6.185596977902816e-05,
            "display_hi": 6.185596977902816e-05
          }
        },
        {
          "global_angular_cutoff": 160,
          "trial_translation_tail_upper": {
            "lo_num": "5889733039962619287587127247097699928771026340567314372673939062541945979695518358164",
            "hi_num": "5889733039962619287587127247097699928771026340567314372673939062541945982599082683121",
            "denominator_power_two": 512,
            "display_lo": 4.392763582784882e-70,
            "display_hi": 4.392763582784882e-70
          },
          "actual_tail_upper": {
            "lo_num": "533262221664429626265855349286210207196206841294143764338452392052840759483307668651278722301926044557247822211813675850146539122247568825362958195892",
            "hi_num": "533262221664429626265855349286210207196206841294143764338452392052840759483307668651278722301926044557247822211813675850146539122247568828266522520850",
            "denominator_power_two": 512,
            "display_lo": 3.977251348250129e-05,
            "display_hi": 3.977251348250129e-05
          }
        }
      ]
    }
  ],
  "input_hashes": {
    "minimal_width4_directional_norm_certificate.py": "afcfcd2a99b651954bb00f569966eca78516fefe57ea6a84c7490df8774862a1",
    "minimal_width4_angular_arithmetic.py": "c03aadec25bdc3f32d6ecd55c58671deee80098903c129df53c8915858c897f7",
    "MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json": "ca6c26b48f51021408964cc91091dc239f601f10bc0e3482d77edbc7c8b125b3",
    "MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json": "e72755ba66740e94afab6eb37bc34ea4feee47d36859e568a44981b17eac69a0"
  }
}
```


# Complete packet component A1/minimal_width4_interval_jets.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=512;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r

# Standalone whole-boundary verification of exact decimal-rational trial fields.
from fractions import Fraction
NJ=20;CELLS=512;RHO=I.rat(1,64)
source=None
def dec(v):
 f=Fraction(str(v));return I.rat(f.numerator,f.denominator)
def crabs(c):return c.r.abs()+c.i.abs()
def jzero():return [C() for _ in range(NJ+1)]
def jc(c):r=jzero();r[0]=cc(c);return r
def ja(a,b):return [x+y for x,y in zip(a,b)]
def js(a,c):return [x*c for x in a]
def jm(a,b):return [sum((a[j]*b[n-j] for j in range(n+1)),C()) for n in range(NJ+1)]
def ji(a):
 b=jzero();b[0]=C(1)/a[0]
 for n in range(1,NJ+1):b[n]=-sum((a[j]*b[n-j] for j in range(1,n+1)),C())/a[0]
 return b
def exp_ireal(q):
 term=C(1);s=C(1)
 for m in range(1,121):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # |q|<10 at every real center; absolute tail <=3^10*10^121/121!
 tail=I.rat(3**10*10**121,math.factorial(121))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def je(a):
 if a[0].r.l!=0 or a[0].r.h!=0:raise ValueError('exponent constant is not pure imaginary')
 b=jzero();b[0]=exp_ireal(a[0].i)
 for n in range(1,NJ+1):b[n]=sum((a[j]*j*b[n-j] for j in range(1,n+1)),C()).scale(I.rat(1,n))
 return b
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw
def radial_jet(pw,x0):
 return [C(sum((pw[m]*math.comb(m,j)*power(x0,m-j) for m in range(j,9)),I())) if j<=8 else C() for j in range(NJ+1)]
def power(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def cauchy_bound(co,h):
 # Every radius graph in beta box[-.2,1.8] has |r(z)|>28/5 on the rho tube.
 # |exp(ir)|,|exp(ir z)|<2 and |P_n(z)|<=(5/4)^n there.
 K=I(2)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K

```


# Complete packet component A1/minimal_width4_angular_arithmetic.py

```python
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=512;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw

from fractions import Fraction
N=96
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def dec(v):
 q=Fraction(str(v));return I.rat(q.numerator,q.denominator)
ha=hconstants(N)
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
etail=I.rat(81*4**101,math.factorial(101));mom=[]
for r in range(2*N+1):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
 mom.append(C(v.r.enlarge(2*etail),v.i.enlarge(2*etail)))
def osc(poly):return sum((v*mom[n] for n,v in enumerate(poly)),C())
def ataninv(q):
 r=I(0)
 for n in range(160):r=r+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return r.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)
def normpair(fp,fm):
 a=integ(pmul(fp,[v.conj() for v in fp])).r+integ(pmul(fm,[v.conj() for v in fm])).r
 cross=(e4*osc(pmul(fp,[v.conj() for v in fm]))).r
 return (2*pi*(a-2*cross)).sqrt()
def trialpoly(data):
 co=[C(dec(z[0]),dec(z[1]))*cip(-(n+1))/ha[n] for n,z in enumerate(data['coeffs'])]
 return pcomb(Ps,co)


```


# Complete packet component A1/minimal_width4_derivative_certificate.py

```python
"""Whole-wall exact certificate of the selected actual radial Jacobian source.
No sampled residual or inverse matrix is used as a proof bound.
Reuse the unchanged interval/jet arithmetic of phase074, loaded as source.
All file reads stay in the generation workspace; all writes stay in A1.
"""
from pathlib import Path
import json, math, hashlib, time
OUT=Path(__file__).resolve().parent
base_source=OUT/'minimal_width4_interval_jets.py'
exec(compile(base_source.read_text(encoding='utf-8'),str(base_source),'exec'),globals())
out=OUT
fixture=json.loads((OUT/'MINIMAL_WIDTH4_INPUT.json').read_text())
cur={s:{'control':d['current_control'],'coeffs':d['current_coeffs']} for s,d in fixture['sides'].items()}
upd={'new_response':{s:{'control':d['new_control'],'coeffs':d['new_coeffs']} for s,d in fixture['sides'].items()}}
started=time.time()
records=[]
def powc(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def derivative_cauchy(co,wc,eta):
 ku=2*(1+RHO); kw=I()
 for n,(cn,wn) in enumerate(zip(co,wc)):
  pol=I();dpol=I()
  for m in range(n+1):
   term=I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
   pol=pol+term;dpol=dpol+term*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  fac=2*I(invb,invb,True)*I.rat(5**n,4**n)
  kw=kw+crabs(wn)*fac*pol;ku=ku+crabs(cn)*fac*dpol
 eb=max(e.abs().h for e in eta)
 return kw+I(eb,eb,True)*powc(1+RHO,8)*ku
for si,side in enumerate(['plus','minus']):
 beta=[dec(v) for v in cur[side]['control']]
 newbeta=[dec(v) for v in upd['new_response'][side]['control']]
 eta=[n-b for n,b in zip(newbeta,beta)]
 co=[C(dec(z[0]),dec(z[1])) for z in cur[side]['coeffs']]
 wc=[C(dec(z[0]),dec(z[1])) for z in fixture['sides'][side]['selected_derivative_coeffs']]
 M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 epw=radial_power(eta);epw[0]=epw[0]-6
 K=derivative_cauchy(co,wc,eta);ratio=I.rat(64,CELLS)
 rem=K*powc(ratio,NJ+1)/(1-ratio)
 maxv=0;largest=None
 for cell in range(CELLS):
  x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
  rj=radial_jet(pw,x0);ej=radial_jet(epw,x0);invr=ji(rj);eir=je(js(rj,C(0,1)))
  pj=je(js(jm(rj,xj),C(0,1)))
  R0=js(jm(eir,invr),C(0,-1)/hc[0]);R1=js(jm(eir,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1)/hc[1])
  P0=jc(1);P1=xj
  dr0=jm(ja(jc(C(0,1)),js(invr,-1)),R0)
  dr1=ja(js(R0,hc[0]/hc[1]),js(jm(invr,R1),-2))
  ur=ja(js(jm(xj,pj),C(0,1)),ja(js(dr0,co[0]),js(jm(dr1,P1),co[1])))
  wj=ja(js(R0,wc[0]),js(jm(R1,P1),wc[1]))
  for n in range(1,M):
   R2=ja(js(jm(invr,R1),(2*n+1)*hc[n]/hc[n+1]),js(R0,-hc[n-1]/hc[n+1]))
   P2=js(ja(js(jm(xj,P1),2*n+1),js(P0,-n)),I.rat(1,n+1))
   dr2=ja(js(R1,hc[n]/hc[n+1]),js(jm(invr,R2),-(n+2)))
   ur=ja(ur,js(jm(dr2,P2),co[n+1]));wj=ja(wj,js(jm(R2,P2),wc[n+1]))
   R0,R1=R1,R2;P0,P1=P1,P2
  defect=ja(wj,jm(ej,ur));delta=I.rat(1,CELLS)
  vb=sum((crabs(v)*powc(delta,j) for j,v in enumerate(defect)),I())+rem
  if vb.h>maxv:maxv=vb.h;largest=cell
  if cell%128==0:print(json.dumps({'side':side,'cell':cell,'elapsed':time.time()-started}),flush=True)
 rec={'side':side,'M':M,'control':'exact decimal newbeta minus exact decimal beta', 'eta_linf_upper':I(0,max(e.abs().h for e in eta),True).record(),'cauchy_majorant':K.record(),'cauchy_tail':rem.record(),'source_defect_sup_upper':I(0,maxv,True).record(),'largest_cell':largest}
 records.append(rec);print(json.dumps(rec),flush=True)
 (OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE_PARTIAL.json').write_text(json.dumps(records,indent=2))
result={'scope':'Exact outward whole-wall W+eta*d_r V bound for selected width-4 C089 departure; actual J error requires base V residual and physical reciprocal estimate','dyadic_bits':P,'cells':CELLS,'jet_order':NJ,'rho':'1/64','records':records,'input_sha256':{str(p.relative_to(OUT.parents[5])):hashlib.sha256(p.read_bytes()).hexdigest() for p in [base_source,OUT/'MINIMAL_WIDTH4_INPUT.json']},'elapsed_seconds':time.time()-started}
(OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json').write_text(json.dumps(result,indent=2))
print(json.dumps({'done':True,'elapsed':time.time()-started}),flush=True)

```


# Complete packet component A1/minimal_width4_directional_norm_certificate.py

```python
"""Exact all-angle trial J,C,linear error and finite nonlinear remainder.
Physical discrepancy is bounded separately by derivative_certificate.py and A2.
"""
from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent;A2=OUT.parent/'A2'
src=OUT/'minimal_width4_angular_arithmetic.py'
exec(compile(src.read_text(encoding='utf-8'),str(src),'exec'),globals());out=OUT
fixture=json.loads((OUT/'MINIMAL_WIDTH4_INPUT.json').read_text())
cur={s:{'control':d['current_control'],'coeffs':d['current_coeffs']} for s,d in fixture['sides'].items()}
upd={'new_response':{s:{'control':d['new_control'],'coeffs':d['new_coeffs']} for s,d in fixture['sides'].items()}}

def linpoly(side):
 co=[C(dec(z[0]),dec(z[1])) for z in fixture['sides'][side]['selected_derivative_coeffs']]
 return pcomb(Ps,[c*cip(-(n+1))/ha[n] for n,c in enumerate(co)])
fp=trialpoly(cur['plus']);fm=trialpoly(cur['minus']);wp=linpoly('plus');wm=linpoly('minus')
np=trialpoly(upd['new_response']['plus']);nm=trialpoly(upd['new_response']['minus'])
def pairreal(xp,xm,yp,ym):
 diag=integ(pmul(xp,[v.conj() for v in yp])).r+integ(pmul(xm,[v.conj() for v in ym])).r
 cross=(e4*osc(pmul(xp,[v.conj() for v in ym]))).r+(e4*osc(pmul(yp,[v.conj() for v in xm]))).r
 return 2*pi*(diag-cross)*(4*pi)*(4*pi)
cp=pscale(wp,I.rat(1,2));cm=pscale(wm,I.rat(-1,2))
lp=padd(fp,wp);lm=padd(fm,wm)
rp=padd(np,pscale(lp,-1));rm=padd(nm,pscale(lm,-1))
forward=lambda x:sum(x,C())*4*pi
Jd=forward(padd(wp,pscale(wm,-1)));Cd=forward(padd(cp,pscale(cm,-1)))
Rnorm=4*pi*normpair(fp,fm);Jnorm=4*pi*normpair(wp,wm);Cnorm=4*pi*normpair(cp,cm)
record={'scope':'EXACT trial values including all angles and forward point; actual physical enclosures require certified field/source errors','Rnorm':Rnorm.record(),'Jnorm':Jnorm.record(),'Cnorm':Cnorm.record(),'linear_residual_norm':(4*pi*normpair(lp,lm)).record(),'nonlinear_remainder_norm':(4*pi*normpair(rp,rm)).record(),'slope_Re_RJ':pairreal(fp,fm,wp,wm).record(),'C_R_pairing':pairreal(cp,cm,fp,fm).record(),'J_forward_real':Jd.r.record(),'J_forward_imag':Jd.i.record(),'C_forward_real':Cd.r.record(),'C_forward_imag':Cd.i.record(),'eta_convention':'exact decimal endpoint minus exact decimal start','input_hashes':{str(p.name):hashlib.sha256(p.read_bytes()).hexdigest() for p in [src,OUT/'MINIMAL_WIDTH4_INPUT.json']}}
(OUT/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json').write_text(json.dumps(record,indent=2));print(json.dumps(record),flush=True)

```


# Complete packet component A1/minimal_width4_endpoint_norms.py

```python
"""Exact endpoint norms using only the selected compact coefficient fixture."""
from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent;src=p/'minimal_width4_directional_norm_certificate.py'
exec(compile(src.read_text().split('record={')[0],str(src),'exec'),globals())
rows=[{'case':0,'trial_f_norm':Rnorm.record()},{'case':1,'trial_f_norm':(4*pi*normpair(np,nm)).record()}]
record={'scope':'Exact all-angle endpoint trial norms from the minimal selected width-4 fixture, physical error separate.','records':rows,'input_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [src,p/'MINIMAL_WIDTH4_INPUT.json']}}
(p/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json').write_text(json.dumps(record,indent=2),encoding='utf-8');print(json.dumps(record,indent=2))

```


# Complete packet component A1/minimal_width4_physical_enclosures.py

```python
"""Exact arithmetic binding of A1 reciprocal proof to A1/A2 whole-wall data."""
from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent;A2=OUT.parent/'A2'
src=OUT/'minimal_width4_angular_arithmetic.py'
code=src.read_text().split("source=json.loads((out/'CERT_INPUTS.json')")[0]
code=code.replace('P=256','P=512')
exec(compile(code,str(src),'exec'),globals());out=OUT
def load(p):return json.loads(p.read_text())
def interval(d):
 bits=d['denominator_power_two'];assert bits<=P
 return I(int(d['lo_num'])<<(P-bits),int(d['hi_num'])<<(P-bits),True)
def upper(d):
 v=interval(d);return I(v.h,v.h,True)
trace0=load(A2/'TRACE_REFINED_P512_00.json');trace1=load(A2/'TRACE_LARGER_P512_01.json')
dsrc=load(OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json');norms=load(OUT/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json');an=load(OUT/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json')
factor_point=8192*pi;factor_l2=factor_point*(4*pi).sqrt()
error0=I();error1=I();jerror=I();jpoint=I();rows=[]
for t0,t1,ds in zip(trace0['records'],trace1['records'],dsrc['records']):
 assert t0['side']==t1['side']==ds['side']
 b0=upper(t0['sup_value_upper']);b1=upper(t0['sup_dmu_upper']);d0=upper(ds['source_defect_sup_upper']);eta=upper(ds['eta_linf_upper'])
 B=d0+eta*(I.rat(45,29)*b1+7*b0)
 q0=upper(t0['whole_wall_L2_upper']);G0=upper(t0['whole_wall_gradient_L2_upper']);q1=upper(t1['whole_wall_L2_upper'])
 sqrtA=(512*pi).sqrt();srcL2=sqrtA*d0+eta*(9*G0+7*q0)
 e0=16*(4*pi).sqrt()*sqrtA*q0;e1=16*(4*pi).sqrt()*sqrtA*q1
 ej=16*(4*pi).sqrt()*sqrtA*srcL2;ep=16*sqrtA*srcL2
 error0=error0+e0;error1=error1+e1;jerror=jerror+ej;jpoint=jpoint+ep
 rows.append({'side':t0['side'],'B_source_over_sqrtA_upper':B.record(),'current_far_error_upper':e0.record(),'new_far_error_upper':e1.record(),'jacobian_far_error_upper':ej.record(),'jacobian_point_error_upper':ep.record()})
E0=I(error0.h,error0.h,True);E1=I(error1.h,error1.h,True);EJ=I(jerror.h,jerror.h,True);EP=I(jpoint.h,jpoint.h,True)
nr=interval(norms['Rnorm']);nj=interval(norms['Jnorm']);nc=interval(norms['Cnorm'])
before=nr.enlarge(E0);after=interval(an['records'][1]['trial_f_norm']).enlarge(E1)
linear=interval(norms['linear_residual_norm']).enlarge(E0+EJ)
nonlin=interval(norms['nonlinear_remainder_norm']).enlarge(E0+E1+EJ)
slope=interval(norms['slope_Re_RJ']).enlarge(E0*nj+EJ*nr+E0*EJ)
cr=interval(norms['C_R_pairing']).enlarge(E0*nc+(EJ/2)*nr+E0*(EJ/2))
record={'scope':'AUTHOR exact complete-PDE selected width-4 departure enclosures from PROOF.md §§3–4; independent review required','normalization':'f=4pi FF1 at normalized k1; norms and point errors divide by original k','side_errors':rows,'R_current':before.record(),'R_updated':after.record(),'strict_actual_decrease':after.h<before.l,'actual_ratio_upper':(after/before).record(),'Jnorm':nj.enlarge(EJ).record(),'Cnorm':nc.enlarge(EJ/2).record(),'linear_residual_norm':linear.record(),'finite_nonlinear_remainder_norm':nonlin.record(),'slope_Re_RJ':slope.record(),'strict_first_order_descent':slope.h<0,'C_R_pairing':cr.record(),'total_J_point_error':EP.record(),'total_C_point_error':(EP/2).record(),'J_forward_real':interval(norms['J_forward_real']).enlarge(EP).record(),'J_forward_imag':interval(norms['J_forward_imag']).enlarge(EP).record(),'C_forward_real':interval(norms['C_forward_real']).enlarge(EP/2).record(),'C_forward_imag':interval(norms['C_forward_imag']).enlarge(EP/2).record(),'uniform_remainder_K':'NOT_ESTABLISHED; finite selected full-step remainder only','input_hashes':{str(p.relative_to(OUT.parent)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [A2/'TRACE_REFINED_P512_00.json',A2/'TRACE_LARGER_P512_01.json',OUT/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json',OUT/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json',OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json']}}
(OUT/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json').write_text(json.dumps(record,indent=2))
print(json.dumps({k:v for k,v in record.items() if k not in ['side_errors','input_hashes']},indent=2))

```


# Complete packet component A1/minimal_width4_optical_consistency.py

```python
"""Reuse optical identities only as checks of actual geometric C, with point errors."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
code=(p/'minimal_width4_directional_norm_certificate.py').read_text().split('record={')[0]
exec(compile(code,str(p/'minimal_width4_directional_norm_certificate.py'),'exec'),globals())
phys=json.loads((p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json').read_text())
def as_i(d):return I(int(d['lo_num']),int(d['hi_num']),True)
def up(d):
 v=as_i(d);return I(v.h,v.h,True)
def rad_err(key):return (as_i(phys[key]).h-as_i(phys[key]).l)/(2*S)
E0=sum((up(r['current_far_error_upper']) for r in phys['side_errors']),I())
EJ=sum((up(r['jacobian_far_error_upper']) for r in phys['side_errors']),I())
CP=up(phys['total_C_point_error']);MC=(4*pi*normpair(pscale(fp,I.rat(1,2)),pscale(fm,I.rat(-1,2))))
cm_pair=pairreal(cp,cm,pscale(fp,I.rat(1,2)),pscale(fm,I.rat(-1,2)))
ck=I(1)/(16*pi*pi)
lm=Cd.i-2*ck*cm_pair
lm_error=CP+2*ck*((EJ/2)*MC+(E0/2)*Cnorm+E0*EJ/4)
lhs=lm.enlarge(lm_error)
rhs=as_i(phys['slope_Re_RJ'])*ck/2
trialdef=lm-pairreal(fp,fm,wp,wm)*ck/2
rec={'scope':'Reused optical derivative identity consistency; no separate attainability theorem','actual_L_M_C_enclosure':lhs.record(),'actual_ck_over2_slope_enclosure':rhs.record(),'trial_A4_defect':trialdef.record(),'both_intervals_strictly_negative':lhs.h<0 and rhs.h<0,'actual_C_is_from_same_real_geometry':True,'point_error_used_not_L2_embedding':True}
(p/'MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec,indent=2))

```


# Complete packet component A1/minimal_width4_angular_bounds.py

```python
"""Exact H2 norms and full physical angular-tail bounds for the selected J/C."""
from pathlib import Path
import json,hashlib,math
p=Path(__file__).resolve().parent
src=p/'minimal_width4_directional_norm_certificate.py'
angular_directional_source=src
code=src.read_text(encoding='utf-8').split('record={')[0]
exec(compile(code,str(src),'exec'),globals())
phys=json.loads((p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json').read_text())
def ii_record(d):
    sh=P-d['denominator_power_two'];assert sh>=0
    return I(int(d['lo_num'])<<sh,int(d['hi_num'])<<sh,True)
def upper(d):
    u=ii_record(d);return I(u.h,u.h,True)
EJ=sum((upper(r['jacobian_far_error_upper']) for r in phys['side_errors']),I())
def deriv(a):return [v*n for n,v in enumerate(a)][1:]
def helmholtz_sphere(a,s):
    da=deriv(a);dda=deriv(da)
    aa=padd(padd(dda,pscale(da,2*s)),pscale(a,s*s))
    bb=padd(da,pscale(a,s))
    return padd(padd(a,pscale(pmul([C(1),C(),C(-1)],aa),-1)),pmul([C(),C(2)],bb))
for r in range(len(mom),2*(N+2)+1):
    v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
    mom.append(C(v.r.enlarge(2*etail),v.i.enlarge(2*etail)))
def poly_norm(a):return (2*pi*integ(pmul(a,[v.conj() for v in a])).r).sqrt()*4*pi
rows=[]
for name,a,b,err in [('J',wp,wm,EJ),('C',cp,cm,EJ/2)]:
    h2=normpair(helmholtz_sphere(a,C(0,-2)),helmholtz_sphere(b,C(0,2)))*4*pi
    eh2=err*I.rat(5862,16)
    pn=poly_norm(a)+poly_norm(b)
    tails=[]
    for M in [16,32,64]:
        cutoff=N+M
        eps=I.rat(8*2**(M+1),math.factorial(M+1))
        trialtail=eps*pn
        physicaltail=trialtail+eh2/I(1+(cutoff+1)*(cutoff+2))
        tails.append({'global_angular_cutoff':cutoff,'trial_translation_tail_upper':trialtail.record(),'actual_tail_upper':physicaltail.record()})
    rows.append({'quantity':name,'trial_H2_norm':h2.record(),'H2_error_upper':eh2.record(),'actual_H2_norm':h2.enlarge(eh2).record(),'tails':tails})
record={'scope':'Actual complete J/C H2 and omitted global angular tails, including all physical feedback; f=4pi FF1, k-normalized1. All norms divide by original k.','spectral_H2_convention':'sum_lm(1+l(l+1))^2|f_lm|^2','proof':'H2 response constant5862 versus L2 constant16 applied to the same explicit trace-discrepancy bound, not an arbitrary L2-to-H2 implication; translation Taylor truncation of exp(plusminus2imu) has sup error<=8*2^(M+1)/(M+1)!, so degree96+M trial projection error is at most that factor times summed local polynomial L2 norms. Physical error tail uses its H2 norm divided by1+(L+1)(L+2).','records':rows,'input_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [angular_directional_source,p/'minimal_width4_angular_arithmetic.py',p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json',p/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json']}}
(p/'MINIMAL_WIDTH4_ANGULAR_BOUNDS.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))

```


# Complete packet component A1/FINAL_GEOMETRY_BINDING.json

```json
{
  "scope": "Exact coefficient/endpoints binding for selected width-4 departure; full geometric admissibility uses the established Bernstein-box theorem.",
  "eta_matches_A2_exact_step": true,
  "coefficient_segment_in_frozen_box": true,
  "maximum_coefficient_speed": "2",
  "positive_axis_width": "4",
  "negative_axis_width": "20000000000000001/5000000000000000",
  "widths_exceed_pi_via_pi_less_than_22_over_7": true,
  "control_bounds": {
    "plus": {
      "eta_linf_bound": "2",
      "eta_dmu_bound": "8",
      "eta_ddmu_bound": "28",
      "great_circle_second_derivative_bound": "36"
    },
    "minus": {
      "eta_linf_bound": "94364760067581/1250000000000000",
      "eta_dmu_bound": "15098361610813/50000000000000",
      "eta_ddmu_bound": "5284426563784543/2500000000000000",
      "great_circle_second_derivative_bound": "6039344644325193/2500000000000000"
    }
  },
  "input_sha256": {
    "REFINED_ESCAPE_BEFORE.json": "e175cc80bd310a3543acb2f8527d400806ed25a1b16e603f6e52ae0c5d6d6022",
    "REFINED_LARGER_RESPONSE.json": "cce9713c88a6826518d7b7c2cc14ef8034a9c46b0464b680d6d7e614994be032",
    "EXACT_LARGER_STEP.json": "d0719482d70002430b0a109a4d986967559bca86f6b76befadf77f56befca4f4"
  }
}
```


# Complete packet component A1/MINIMAL_CROSS_BINDING.json

```json
{
  "scope": "Exact agreement of compact A1 primal inputs with compact A2 retained wall inputs. Author repeated norm enclosures overlap after exact selected-W collapse; this is not a nonauthor audit.",
  "endpoint_checks": [
    {
      "case": 0,
      "side": "plus",
      "control_and_all_primal_coefficients_exactly_equal": true
    },
    {
      "case": 0,
      "side": "minus",
      "control_and_all_primal_coefficients_exactly_equal": true
    },
    {
      "case": 1,
      "side": "plus",
      "control_and_all_primal_coefficients_exactly_equal": true
    },
    {
      "case": 1,
      "side": "minus",
      "control_and_all_primal_coefficients_exactly_equal": true
    }
  ],
  "norm_interval_overlap_checks": {
    "Rnorm": true,
    "Jnorm": true,
    "Cnorm": true,
    "linear_residual_norm": true,
    "nonlinear_remainder_norm": true,
    "slope_Re_RJ": true,
    "C_R_pairing": true,
    "J_forward_real": true,
    "J_forward_imag": true,
    "C_forward_real": true,
    "C_forward_imag": true
  },
  "input_hashes": {
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382",
    "RETAINED_FROZEN_ENDPOINTS.json": "14448d6dd383893105ab00a394ef8e3861d220a983d090efcf4e98bd2d57911e",
    "MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json": "e72755ba66740e94afab6eb37bc34ea4feee47d36859e568a44981b17eac69a0",
    "REF512_LARGER_DIRECTIONAL_NORMS.json": "10b04548c6e3f3442bc0f4cc1791d07e62c53b8f200da3e86e729448eabd998d"
  }
}
```


# Complete packet component A1/LEXICAL_INPUT_BINDING.json

```json
{
  "scope": "Exact direct lexical parsing of all carrying raw coefficients/controls and selected-W combination; no binary float-roundtrip assumption.",
  "parse_float": "fractions.Fraction",
  "rational_scalar_equalities_checked": 1218,
  "all_equalities_hold": true,
  "input_hashes": {
    "REFINED_ESCAPE_BEFORE.json": "e175cc80bd310a3543acb2f8527d400806ed25a1b16e603f6e52ae0c5d6d6022",
    "REFINED_LARGER_RESPONSE.json": "cce9713c88a6826518d7b7c2cc14ef8034a9c46b0464b680d6d7e614994be032",
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  }
}
```


# Complete packet component A1/minimal_width4_geometry.py

```python
"""Exact cross-binding of the parent-selected departure; no floating comparison."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
p=Path(__file__).resolve().parent;a2=p.parent/'A2'
paths=[p/'MINIMAL_WIDTH4_INPUT.json']
fixture=json.loads(paths[0].read_text(encoding='utf-8'))
old={s:{'control':d['current_control']} for s,d in fixture['sides'].items()}
new={s:{'control':d['new_control']} for s,d in fixture['sides'].items()}
exacteta=[F(x) for s in ['plus','minus'] for x in fixture['sides'][s]['eta']]
st={'eta':[(x.numerator,x.denominator) for x in exacteta],'positive_axis_width':'4','negative_axis_width':'20000000000000001/5000000000000000'}
eta=[];bounds={}
for side in ['plus','minus']:
    b=[F(str(x)) for x in old[side]['control']]
    n=[F(str(x)) for x in new[side]['control']]
    assert len(b)==len(n)==9
    assert all(F(-1,5)<=x<=F(9,5) for x in b+n)
    e=[v-u for u,v in zip(b,n)];eta+=e
    d=[4*(e[i+1]-e[i]) for i in range(8)]
    dd=[14*(e[i+2]-2*e[i+1]+e[i]) for i in range(7)]
    bounds[side]={'eta_linf_bound':str(max(map(abs,e))),'eta_dmu_bound':str(max(map(abs,d))),'eta_ddmu_bound':str(max(map(abs,dd))),'great_circle_second_derivative_bound':str(max(map(abs,dd))+max(map(abs,d)))}
assert eta==[F(int(x),int(y)) for x,y in st['eta']]
pos=4+F(str(new['plus']['control'][8]))-F(str(new['minus']['control'][8]))
neg=4+F(str(new['minus']['control'][0]))-F(str(new['plus']['control'][0]))
assert pos==F(st['positive_axis_width']) and neg==F(st['negative_axis_width'])
record={'scope':'Exact coefficient/endpoints binding for selected width-4 departure; full geometric admissibility uses the established Bernstein-box theorem.','eta_matches_exact_fixture':True,'coefficient_segment_in_frozen_box':True,'maximum_coefficient_speed':str(max(map(abs,eta))),'positive_axis_width':str(pos),'negative_axis_width':str(neg),'widths_exceed_pi_via_pi_less_than_22_over_7':pos>F(22,7) and neg>F(22,7),'control_bounds':bounds,'input_sha256':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in paths}}
(p/'MINIMAL_WIDTH4_GEOMETRY_BINDING.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))

```


# Complete packet component A1/MINIMAL_WIDTH4_GEOMETRY_BINDING.json

```json
{
  "scope": "Exact coefficient/endpoints binding for selected width-4 departure; full geometric admissibility uses the established Bernstein-box theorem.",
  "eta_matches_exact_fixture": true,
  "coefficient_segment_in_frozen_box": true,
  "maximum_coefficient_speed": "2",
  "positive_axis_width": "4",
  "negative_axis_width": "20000000000000001/5000000000000000",
  "widths_exceed_pi_via_pi_less_than_22_over_7": true,
  "control_bounds": {
    "plus": {
      "eta_linf_bound": "2",
      "eta_dmu_bound": "8",
      "eta_ddmu_bound": "28",
      "great_circle_second_derivative_bound": "36"
    },
    "minus": {
      "eta_linf_bound": "94364760067581/1250000000000000",
      "eta_dmu_bound": "15098361610813/50000000000000",
      "eta_ddmu_bound": "5284426563784543/2500000000000000",
      "great_circle_second_derivative_bound": "6039344644325193/2500000000000000"
    }
  },
  "input_sha256": {
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382"
  }
}
```


# Complete packet component A1/check_final_receipt.py

```python
"""Check every selected displayed outer bound against its exact dyadic endpoints."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,datetime
p=Path(__file__).resolve().parent
physical=p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json';angular=p/'MINIMAL_WIDTH4_ANGULAR_BOUNDS.json'
r=json.loads(physical.read_text());a=json.loads(angular.read_text())
def endpoints(d):return F(int(d['lo_num']),2**d['denominator_power_two']),F(int(d['hi_num']),2**d['denominator_power_two'])
claims={'R_current':('181.53871580','181.53873368'),'R_updated':('180.21723578','180.21745610'),'Jnorm':('19.16364653','19.17497249'),'Cnorm':('10.86629599','10.87195897'),'linear_residual_norm':('181.10066210','181.11200594'),'slope_Re_RJ':('-263.16161349','-261.10517178'),'finite_nonlinear_remainder_norm':('2.53149140','2.54305556')}
for name,(lo,hi) in claims.items():
    x,y=endpoints(r[name]);assert F(lo)<x<=y<F(hi),(name,x,y)
for name,bound in [('actual_ratio_upper','0.992721885'),('total_J_point_error','0.001597497'),('total_C_point_error','0.000798749')]:assert endpoints(r[name])[1]<F(bound)
for row,lo,hi,tail in zip(a['records'],['553.5448','261.3989'],['557.6945','263.4737'],['0.000123712','0.000061856']):
    x,y=endpoints(row['actual_H2_norm']);assert F(lo)<x<=y<F(hi)
    cut=next(x for x in row['tails'] if x['global_angular_cutoff']==128)
    assert endpoints(cut['actual_tail_upper'])[1]<F(tail)
assert r['strict_actual_decrease'] and r['strict_first_order_descent']
o=json.loads((p/'MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json').read_text());assert o['both_intervals_strictly_negative']
files=[p/'SELECTED_FOUNDATION.md',p/'FINAL_DEPARTURE_PROOF.md',p/'MINIMAL_WIDTH4_INPUT.json',physical,angular,p/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json']
receipt={'verdict':'CHECKPOINT','original_target':'UNRESOLVED','completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'no_pending_author_computation':True,'minimal_rerun_complete':True,'all_stated_mathematical_outer_enclosures_unchanged':True,'exact_rational_bound_checks_pass':True,'author_only':'Independent final acceptance and root adjudication are separate.','first_open_arrow':'Uniform realization of further residual-decreasing real controls with bounded higher-order cost and a useful complete second remainder throughout a nondegenerate neighborhood.','hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in files}}
(p/'FINAL_RECEIPT.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');print(json.dumps(receipt,indent=2))

```


# Complete packet component A1/FINAL_RECEIPT.json

```json
{
  "verdict": "CHECKPOINT",
  "original_target": "UNRESOLVED",
  "completed_utc": "2026-09-30T05:40:11.571384+00:00",
  "no_pending_author_computation": true,
  "minimal_rerun_complete": true,
  "all_stated_mathematical_outer_enclosures_unchanged": true,
  "exact_rational_bound_checks_pass": true,
  "author_only": "Independent final acceptance and root adjudication are separate.",
  "first_open_arrow": "Uniform realization of further residual-decreasing real controls with bounded higher-order cost and a useful complete second remainder throughout a nondegenerate neighborhood.",
  "hashes": {
    "SELECTED_FOUNDATION.md": "4a2fd4bb9b7fd624a10627e97f1b22a8b39d5d7d38ee9428fa69471b36012b27",
    "FINAL_DEPARTURE_PROOF.md": "1e533f2eecfc3b8505eebe60dbef90a6e2aa075edaf4b5e81133462ecd3b2d50",
    "MINIMAL_WIDTH4_INPUT.json": "ab40a277e807a1eb1cb9cd5374624e89fcb05e8dac8ed0fb9d00c49abc197382",
    "MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json": "ca6c26b48f51021408964cc91091dc239f601f10bc0e3482d77edbc7c8b125b3",
    "MINIMAL_WIDTH4_ANGULAR_BOUNDS.json": "e00056563e568cea7ce3567383b8a0efc15b26eda51acc1f6e1204fc28c8fde8",
    "MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json": "b3633e9495da5972650c140f6c348f722fc4c2b9c0e0632fa4f8f08c4034dbaa"
  }
}
```


# Complete packet component A2/TRACE_REFINED_P512_00.json

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 512,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "REFINED_CERT_INPUTS.json",
  "case": 0,
  "records": [
    {
      "side": "plus",
      "M": 96,
      "K": {
        "lo_num": "80323484063145341688915473514375557641102283146840821280195699178103822664561663627033122253072763070338966358462807482791722564875696721115627128850537264918694",
        "hi_num": "80323484063145341688915473514375557641102283764586726876191553278695689592459280993173403788678913745561873221788871542353446632546302396509150170440963683231213",
        "denominator_power_two": 512,
        "display_lo": 5990799.128600676,
        "display_hi": 5990799.128600676
      },
      "tail_value": {
        "lo_num": "9952788105470511117530095887658345446485309842085182848115302139623369715954507092622415883790609136621681841770524029758831774987906749176563",
        "hi_num": "9952788105470511117530095887658345446485309918629348892824334799699043503708194612818654400928071078861067584720295906003167187479212637272468",
        "denominator_power_two": 512,
        "display_lo": 7.423128491603566e-13,
        "display_hi": 7.423128491603566e-13
      },
      "tail_derivative": {
        "lo_num": "107740353068590492920280077997599826364695834084835259356969304990300066228024104207222312287159599705234937606000461268429319511640517403657612323",
        "hi_num": "107740353068590492920280077997599826364695834913436791671808113397427817219570307854420907983532216295968036757109306081899428114060688114565493716",
        "denominator_power_two": 512,
        "display_lo": 8.035642636853596e-09,
        "display_hi": 8.035642636853596e-09
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "379559526031061130031382847773553619853309225732392951126292349502330949094279757605698075630331350123285053010045193394375047133293610480206521",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 2.8308842729125082e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "864017937883281602555613805744415535721846716987809176767468544481024697201268244358370768166048068548920070144788176073390232702815117725479852790",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 6.44414017860249e-08
      },
      "largest_cell": 0,
      "whole_wall_L2_upper": {
        "lo_num": "856797465979743437911627545410168179186975890917495311255370380551781237315443470899974915497169269360626382175380737510060927504341179632936050",
        "hi_num": "856797465979743437911627545410168179186975892839517638408808983806754258411067704964572553858630322794428276900507757596788765622502933595026715",
        "denominator_power_two": 512,
        "display_lo": 6.390287438905844e-11,
        "display_hi": 6.390287438905844e-11
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "312717223947715570957193897558546802218967751517550000206677818302786344429406215479564132868026739567466169486011374693426420791917334031087786317",
        "hi_num": "312717223947715570957193897558546802218967753915637322084542476020146017475976136568419004080326675495859240298573484371926875185736400251500353128",
        "denominator_power_two": 512,
        "display_lo": 2.3323516087171038e-08,
        "display_hi": 2.3323516087171038e-08
      }
    },
    {
      "side": "minus",
      "M": 96,
      "K": {
        "lo_num": "10424263794555904876961034330447370352420507247505036997753567003048161919577636525152802209105064488537999460714051993341066920106009607802984967022304493888298147",
        "hi_num": "10424263794555904876961034330447370352420507248122782903349310230350433889922008345896218394835628799132177848522816199224795384938640566570792292534833182461991465",
        "denominator_power_two": 512,
        "display_lo": 777477112.5171193,
        "display_hi": 777477112.5171193
      },
      "tail_value": {
        "lo_num": "1291658223156514301319633488155540504468334464465993464687179094852128183668065282660937981433028165765959384403868779925305998668608584727086619",
        "hi_num": "1291658223156514301319633488155540504468334464542537630731856824823796258683543831388524706355100787387171203971098761310170571688024713489614642",
        "denominator_power_two": 512,
        "display_lo": 9.633627136557917e-11,
        "display_hi": 9.633627136557917e-11
      },
      "tail_derivative": {
        "lo_num": "13982384788272575385256649599782033895227501768482160111447954727359266463661616408416462354438448898440191187512508666802855336444640588039959385936",
        "hi_num": "13982384788272575385256649599782033895227501769310761643762454679692569328286316766756692592680588180721469307444854248148497891461680098484148435127",
        "denominator_power_two": 512,
        "display_lo": 1.0428538998568752e-06,
        "display_hi": 1.0428538998568752e-06
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1293353865074080159483577206897173123825940217863911473140453974975100761047943861332348581030968694525505458762680439962503824934710781047937624",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.646273811737229e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13984960564979785153385912744395860864413490218997038759190951387842025310008850046716330182130288131280954832429266309455115609564988799591817245467",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.043046010060174e-06
      },
      "largest_cell": 511,
      "whole_wall_L2_upper": {
        "lo_num": "51815745249660809215252675117096619628252898046512741243796709445345127235187078075440808942754082952686989604052402644040447612921664703131431946",
        "hi_num": "51815745249660809215252675117096619628252898049583243318249169087176578296899177316951489575102456265307457009909660486490694377261378594046522762",
        "denominator_power_two": 512,
        "display_lo": 3.8645948331303885e-09,
        "display_hi": 3.8645948331303885e-09
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "40478836639020835055146126593184145436865337164966257394140866381291493183229973726877251678364216798330284518910021094437094698617946586848655140915",
        "hi_num": "40478836639020835055146126593184145436865337167365048437723337693491495407046502315577855631065319454613735182610751623450491219071138650357952650825",
        "denominator_power_two": 512,
        "display_lo": 3.0190495605640837e-06,
        "display_hi": 3.0190495605640837e-06
      }
    }
  ]
}
```


# Complete packet component A2/TRACE_LARGER_P512_01.json

```json
{
  "scope": "Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder",
  "dyadic_bits": 512,
  "cells": 512,
  "jet_order": 20,
  "rho": "1/64",
  "source": "LARGER_CERT_INPUTS.json",
  "case": 1,
  "records": [
    {
      "side": "plus",
      "M": 96,
      "K": {
        "lo_num": "120536905361325296608615236080391513850570378105658497166932400785868475477793194938431026401262845164246602131828653614820748885088188973319606276366714639163259060",
        "hi_num": "120536905361325296608615236080391513850570378106276243072528144013392986838302783358068809483453782887423648971071964965404316675825035727800887841962636831378206758",
        "denominator_power_two": 512,
        "display_lo": 8990053108.69197,
        "display_hi": 8990053108.69197
      },
      "tail_value": {
        "lo_num": "14935585675134689530978858747844351149109347592920969629200558901014933798706711258379639166396358875933507701558095138660648663922096921380527488",
        "hi_num": "14935585675134689530978858747844351149109347592997513795245236631014139294251216262502431645028283981372150230361644697515906063467204192022887930",
        "denominator_power_two": 512,
        "display_lo": 1.1139468698518739e-09,
        "display_hi": 1.1139468698518739e-09
      },
      "tail_derivative": {
        "lo_num": "161679848588429461985636285782379078953558560457311342088900221611901089075828536044996505353264355740391068513323745318164187593908688044932978714677",
        "hi_num": "161679848588429461985636285782379078953558560458139943621214721564532488451597166215340608619094749567493722265126284085566471123612980693532336521075",
        "denominator_power_two": 512,
        "display_lo": 1.2058634001413657e-05,
        "display_hi": 1.2058634001413657e-05
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "17102564036907596452742262881067896636591621471938439277621969210445109575505307349865030388715724837690544475533013617352591021591228284184485789",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.2755674996442776e-09
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "166581295521659856475047412113902327707449076292737885909314710081227329478431864251803150700037943792616440715668913033626706854100806947669958914340",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 1.2424200614452944e-05
      },
      "largest_cell": 0,
      "whole_wall_L2_upper": {
        "lo_num": "599799452268272066173382569716403668606803996060701748473059012474251182437411033620227338869269630168251287938244306238396423491484007630724942114",
        "hi_num": "599799452268272066173382569716403668606803996063772186177144011775946996154385758997967700955016052631394845174274900194551422999565194459692457870",
        "denominator_power_two": 512,
        "display_lo": 4.4735086854040276e-08,
        "display_hi": 4.4735086854040276e-08
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "468064430754398657958044384564427798594809040210710673992912522788333942934220986437873949871221579921128705079476713822126085420352677585113835106373",
        "hi_num": "468064430754398657958044384564427798594809040213109465023605740122774162484567136554593551152708100048444552969222588064192706224148470149107764085005",
        "denominator_power_two": 512,
        "display_lo": 3.49098400872157e-05,
        "display_hi": 3.49098400872157e-05
      }
    },
    {
      "side": "minus",
      "M": 96,
      "K": {
        "lo_num": "9958119153436403703700892528307930546451512109572310478347731744118616170263024737358421301066200641165403906179256761016390655163185070643926830228587355990463326",
        "hi_num": "9958119153436403703700892528307930546451512110190056383943474971420668389158858451105253007446565169945320856079816854172762942506987722524122171448302068755246678",
        "denominator_power_two": 512,
        "display_lo": 742710456.8821965,
        "display_hi": 742710456.8821965
      },
      "tail_value": {
        "lo_num": "1233898790860029847175916380774919927312469270841967050792151636551687042822688905765026756942461052045255463854466429027525643896875290568044164",
        "hi_num": "1233898790860029847175916380774919927312469270918511216836829366523327888695548957105972327507782727905083801762721172000563591483918024211958485",
        "denominator_power_two": 512,
        "display_lo": 9.202837610050046e-11,
        "display_hi": 9.202837610050046e-11
      },
      "tail_derivative": {
        "lo_num": "13357130682315660242800319952800047487432810209617270748689440344477233908133153503321523933438846954254468289862292589427111884561374574012016374595",
        "hi_num": "13357130682315660242800319952800047487432810210445872281003940296810242013399131110523165584175677712819375737481708504216386672612196028955052298960",
        "denominator_power_two": 512,
        "display_lo": 9.96220318198789e-07,
        "display_hi": 9.96220318198789e-07
      },
      "sup_value_upper": {
        "lo_num": "0",
        "hi_num": "1235359577190567778599205606931002698879008004185732242274808160935424146320210270025953757962034570520105322042361370526194023567993121281394548",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.213732652238677e-11
      },
      "sup_dmu_upper": {
        "lo_num": "0",
        "hi_num": "13359107908304486456838899158239571068767606077864872758850366245566393858813920680509302740909705785878128123878649344763378779370874724859041699729",
        "denominator_power_two": 512,
        "display_lo": 0.0,
        "display_hi": 9.963677864500616e-07
      },
      "largest_cell": 511,
      "whole_wall_L2_upper": {
        "lo_num": "49498671021274269127611515232647952845158643738172699564043458403041286333510202715880502094103582659669926571633015997626536732570046243445199904",
        "hi_num": "49498671021274269127611515232647952845158643741243201641723078329263339704813399159820892040881336032887352507604407289635239669093890645147261184",
        "denominator_power_two": 512,
        "display_lo": 3.6917795421824923e-09,
        "display_hi": 3.6917795421824923e-09
      },
      "whole_wall_gradient_L2_upper": {
        "lo_num": "38668734082155996193920154508063716208848616386718765637573511312970714651888586802506958120155126610577112836903166990704696505444947700167105573411",
        "hi_num": "38668734082155996193920154508063716208848616389117556681156265745875723999715703969547265496683695631950421726754518564624264453359953131883337218932",
        "denominator_power_two": 512,
        "display_lo": 2.884045944288937e-06,
        "display_hi": 2.884045944288937e-06
      }
    }
  ]
}
```



# MODULE C — COMPLETE CARRYING TEXT

# C089 A3 complete selected proof packet

This is a complete scoped author candidate, not an original-problem proof. It contains all numerical inputs, certificate source and actual exact output. Final verification/root acceptance remain separate.


# Packet component: STATEMENT.md

SHA256: a1db5b72ca58ef369812729a5c5880fa28c1c4e39e5e7f9baa6eaae1f0aa67ee

# C089 A3 exact selected statement

Scope: one actual nonspherical physical pair; all real smooth complete-wall linear controls. AUTHOR_RESEARCH pending independent acceptance. This is not either alternative of the original unrestricted problem.

Fix the ORIGINAL k>0,d and coefficient-one p=exp(ik x.d). Choose Oe3=d and y=k O^T x. Let D+ and D- be the two radial solids with normalized centers ±2e3 and degree8 Bernstein radii given EXACTLY in PROOF.md §1 and ADJOINT_PROBE.json. They are bounded smooth distinct obstacles with connected exteriors; their complete walls and both physical solutions are retained.

Use s(rtheta)=exp(ikr)f(theta)/(4pi r)+O(r^-2), R=f+−f-, and q_j=partial_nu(p+s_j) on each entire physical wall. For EVERY pair of real C-infinity normal velocities h+,h- on these complete walls, without zonal, bandwidth, Bernstein or finite-parameter restrictions, let J h=F+(−h+q+)−F-(−h-q-), using each full exterior Dirichlet-to-far-field map. Set H=max_j||h_j||_infinity in physical length units.

Then, whenever 190/k−150H≥0,

    ||R+Jh||_L2(S2) > (1000/1001)(190/k−150H).

In particular exact complete-data linear cancellation Jh=−R requires

    H > 19/15/k.

At H≤1/(2k), the full L2 residual is strictly larger than 115000/1001/k.

The proof uses the explicit nonzero global degree24 observation polynomial w whose exact rational coefficients are in ADJOINT_PROBE.json. It establishes Re<R,w>>190/k, ||w||_2<1001/1000, and the sum of the L1 norms of the COMPLETE real physical adjoint wall densities <150. No finite input-control matrix or sampled boundary residual is a premise.

This statement neither prohibits smaller inexact corrections nor supplies a nonlinear remainder bound, an iteration, a same-data pair or original-class uniqueness. It does not assert that the full normal budget is feasible inside the finite discovery box. It concerns the actual Euler derivative at this fixed non-diagonal pair. Approximate, higher-order, non-Lipschitz and isolated-root possibilities remain open.


# Packet component: PROOF.md

SHA256: bc8d37565d78dea79e2d8f5e0fe1b974e2f6a35f450a92294e6b527c0b26bc93

# C089 A3: a complete real-wall witness at the nonspherical second endpoint

AUTHOR_RESEARCH. This standalone scoped candidate has a completed exact integer certificate and is pending final independent verification and root acceptance. It is not original-class uniqueness or a same-data pair. RH_MODE=RETHLAS_ONLY; visibility HISTORY_AWARE_WITH_EXACT_DEPENDENCIES.

## 1. Exact geometry and field normalization

Normalize auxiliary coordinates by y=k O^T x, Oe3=d. The original incident field is exactly exp(iy3), with coefficient one. Use the complete radial solids about c+=2e3 and c-=−2e3, with r=6+sum_{j=0}^8 beta_j binom(8,j)t^j(1−t)^(8−j), t=(1+mu)/2, mu=omega3. The exact finite-decimal coefficients are:

plus = [−0.03787222063511271, 0.8769244502230195, −0.2, −0.2, −0.2, −0.2, −0.2, −0.2, −0.2];

minus = [−0.2, 0.6123484839476737, −0.2, −0.2, −0.2, −0.2, −0.2, 1.6397690588037537, 1.8].

These are nondegenerate finite nonspherical obstacles. Their boundaries are real analytic, their exteriors connected, 29/5≤r≤39/5, |grad_S r|≤8. Their centers are retained separately. Each contains its own exclusive B_(1/4)(±7.5e3) with clearance≥1/20 and excludes the other's exclusive ball with clearance≥29/20; hence distinctness has a fixed physical margin. The selected family is only a laboratory inside the unrestricted original problem.

Let U_j=p+s_j be the actual physical solution and q_j=partial_nu U_j on its complete boundary Gamma_j. The scattered far field is normalized by s(rtheta)=exp(ir)f(theta)/(4pi r)+O(r^-2). Set R=f_+−f_−. For every pair of real C-infinity normal velocities h_j on the complete walls, let J h=F_+(−h_+q_+)−F_−(−h_-q_-), where F_j is the complete exterior outgoing Dirichlet-to-far-field map. No restriction to zonal, Bernstein, finite-bandwidth or analytic h is made in the linear statement.

This response is the actual Euler shape derivative. Extend h nu to a smooth compactly supported ambient vector field and use its small-time flow. Pullback to a fixed exterior makes the variational coefficients and boundary operators differentiable; invertibility of the complete exterior problem gives differentiability of the solution by a norm-small inverse perturbation. Differentiating U_t(x+t h nu+o(t))=0 gives the complete trace v=−h partial_nu U. The incidence derivative is zero and the scattered derivative is outgoing. Exterior uniqueness identifies its full far field with F(−hq). This local derivative identification does not assert a finite step of size h or a uniform nonlinear remainder over an amplitude ball.

## 2. Exact reciprocal real adjoint

Fix any w in L2(S2;C). It is an observation functional, not a replacement of the physical incidence. Define the entire Herglotz testing wave

    H_w(y)=integral_S2 exp(−i theta.y) conjugate(w(theta)) dtheta.

For each actual obstacle let V_j=H_w+z_j have zero complete boundary and outgoing z_j, and put t_j=partial_nu V_j. For an outgoing field v with complete trace g, Green representation gives

    f_v(theta)=integral_Gamma [g partial_nu exp(−i theta.y)−partial_nu v exp(−i theta.y)].

The bilinear outgoing Green identity between v and z_j has zero infinity term. Since z_j=−H_w on the complete wall, it gives integral(g partial_nu z_j+partial_nu v H_w)=0. Integration against conjugate(w) therefore proves exactly

    <F_j g,w> = integral_Gamma_j g t_j.

Here the complex inner product is linear in its first variable. Taking the real part and inserting the physical traces −h_j q_j proves

    Re<Jh,w> = −integral_Gamma+ h_+ Re(q_+t_+)
                +integral_Gamma- h_- Re(q_-t_-).                 (2.1)

All physical responses, both complete walls and the fixed original incidence remain. No normal trace is divided by, and its zeros cause no exception. Herglotz existence can equally be obtained by superposing the standard complete Dirichlet problems; it does not assert that H_w is a measured incidence.

The exterior Dirichlet problems used here require no exclusion of interior eigenvalues. With the outgoing fundamental solution exp(i|x−y|)/(4pi|x−y|), represent the outgoing correction by (D−iS)phi. Its exterior trace operator 1/2+K−iS is Fredholm of index zero on a smooth compact wall. A homogeneous nullvector has zero exterior field by Rellich and connected-exterior uniqueness. The interior jump field has trace −phi and satisfies partial_nu u−iu=0; the imaginary interior Green identity forces its boundary trace to vanish, and then its zero Cauchy data force the interior field to vanish. Thus phi=0 and the operator is invertible. Smooth boundary data give the smooth traces used here. This construction applies separately to each complete wall and to the smooth Herglotz boundary value.

Consequently if A≤Re<R,w>, B≥sum_j||Re(q_jt_j)||_L1 with B≥0, and N≥||w||_2 with N>0, then every real smooth complete-wall h with H=max_j||h_j||_infinity obeys

    ||R+Jh||_2 ≥ (A−BH)/N, whenever A−BH≥0.             (2.2)

When A>0 and B>0, exact cancellation requires H≥A/B. If B=0 and A>0, (2.1) excludes exact cancellation for any finite H without division; the case w=0 supplies no positive A. This is an amplitude-cost statement, not nonmembership of −R in the full unbounded range. No finite-dimensional input truncation enters (2.1) or (2.2).

Literature context only: Harbrecht–Hohage, *Fast Methods for Three-dimensional Inverse Obstacle Scattering Problems*, Theorem 3 and its entire Section 5 proof, https://num.math.uni-goettingen.de/hohage/obstacle3D.pdf, paper_id=Harbrecht_Hohage_2007, theorem_id=Theorem_3, arXiv_id=not supplied. Their source uses FF1 and a 1/(4pi) Herglotz factor and assumes simply connected exterior, which holds for these radial solids. Their statement characterizes the adjoint of the Dirichlet-to-far-field map by the reciprocal Herglotz total-field normal derivative, and the real shape adjoint by multiplication with the physical normal derivative and taking a real part. Our signed identity above is proved directly to avoid a normalization or conjugation import. No external inverse theorem is used.

## 3. Complete physical error bounds

On every current wall, R0=8 bounds distance from its own center, a0=29/10 bounds its radial support function below, and area A_G<512pi. For an outgoing field e with boundary value b, the exterior Morawetz multiplier gives

    ||partial_nu e||_2 ≤ 8||grad_Gamma b||_2+7||b||_2.    (3.1)

For completeness the vector field is

    Q=2Re[((y−c).grad(conj e)+conj e+i|y−c|conj e)grad e]
       −(y−c)(|grad e|²−|e|²).

Its divergence is |e_r−ie|²+|grad_tan^r e|²≥0, and its integral on a large sphere tends to zero by the outgoing expansion. On the obstacle wall decompose grad e into partial_nu e and grad_Gamma b. With H0²=integral((y−c).nu)|partial_nu e|², G=||grad_Gamma b|| and B0=[R0 G+(1+R0)||b||]/sqrt(a0), the boundary inequality is H0²≤R0G²+2B0H0. The positive root and H0≥sqrt(a0)||partial_nu e|| yield C1=2R0/a0+sqrt(R0/a0)<8 and C0=2(1+R0)/a0<7. These explicit inequalities reconstruct the needed A1 §3 dependency; no old verdict is a premise.

Let P_j=p+s_j^a and W_j=H_w+z_j^a be the frozen complete trial total fields; their outgoing additions have their sole singularity at c_j inside the actual obstacle. Their exact decimal-rational outgoing coefficients appear in ADJOINT_PROBE.json. They are legitimate full-exterior trial fields, despite their nonzero boundary residuals. Write e_j=P_j|Gamma, a_j=W_j|Gamma, q_j^a=partial_nu P_j and t_j^a=partial_nu W_j. If the continuous certificate gives sup|e_j|≤e0, sup|d_mu e_j|≤e1, and analogous a0,a1, then the radial metric and (3.1) give

    eps_q ≤ sqrt(512pi)[(40/29)e1+7e0],
    eps_t ≤ sqrt(512pi)[(40/29)a1+7a0].                 (3.2)

These bound the actual physical normal errors in L2, including all omitted modes. The gradient norm estimate is ||grad_Gamma e||≤sqrt(512pi)(5/29)sup|d_mu e|. It is a complete continuous boundary estimate, not a sample holdout.

Hence the full-wall density error is bounded, with the product term retained, by

    ||Re(q_jt_j)−Re(q_j^at_j^a)||_L1
       ≤ eps_q||t_j^a||_2+eps_t||q_j^a||_2+eps_q eps_t. (3.3)

The actual numerator can be bound more sharply than a generic far-field norm error. The outgoing physical-to-trial difference has trace −e_j, so §2 gives

    |<f_j−f_j^a,w>|≤sqrt(512pi)e0(||t_j^a||_2+eps_t).  (3.4)

Equations (3.2)–(3.4) are the exact bridge from finite outgoing trial functions to the full physical adjoint. There is no approximate physical load substituted silently.

## 4. Exact witness, continuous integrals, and all tails

The witness is the finite GLOBAL polynomial w(theta)=sum_{n=0}^{24} w_n P_n(theta3), with every decimal string in ADJOINT_PROBE.json interpreted as an exact rational. Its numerical selection as an approximation to R/||R|| is not a premise. It need not have norm exactly one: the program evaluates ||w||²=4pi sum|w_n|²/(2n+1) outward. The carrying inputs are this complete coefficient array, the two exact geometries, the two primal outgoing arrays and the two adjoint outgoing arrays. A hash without those arrays is not a mathematical definition.

Let H_n be the spherical outgoing Hankel function. The finite outgoing fields are sum c_n H_n(r)/H_n(6)P_n(mu), n≤72. Their radial recurrence is H_0=−i exp(ir)/r, H_1=−exp(ir)(1+i/r)/r, H_(n+1)=(2n+1)H_n/r−H_(n−1). It has the exact terminating inverse-power formula

    H_n(r)=exp(ir)sum_{m=0}^n i^(m−n−1)(n+m)!/[2^m m!(n−m)! r^(m+1)].

The regular J_n=Re H_n on the real axis has the entire series

    J_n(r)=r^n/(2n+1)!! sum_{m≥0} (−r²)^m/
       [2^m m! product_{j=1}^m(2n+2j+1)].

The positive identity is

    |H_n(r)|²=r^-2 sum_{m=0}^n
      (2m)!(n+m)!/[2^(2m)(m!)²(n−m)!] r^(-2m).

To verify it without a special-function oracle, put M=r²|H_n|² and L=n(n+1). The radial ODE gives M'''+4(1−L/r²)M'+4LM/r³=0. The finite expression for H_n makes M an even inverse-power polynomial with constant coefficient1; its coefficients obey c_(m+1)=(2m+1)(n−m)(n+m+1)c_m/[2(m+1)], which is exactly the displayed factorial expression. Its first and last terms imply |1/H_n(6)|≤min(6,6^(n+1)/(2n−1)!!). These formulas justify the explicit finite majorants implemented in interval_primitives.py and adjoint_certificate.py; no numerical special-function call is a premise.

At center c_j, expand exp(−ic_j t) conjugate(w(t)) in Legendre coefficients b_n. Then exactly

    H_w(c_j+r omega)=4pi sum_{n≥0}(−i)^n b_n J_n(r)P_n(mu).

The program encloses b_0,...,b_60 by integrating the degree110 exponential Taylor polynomial times exact Legendre polynomials and the exact conjugate polynomial w. The remainder is bounded by 9·2^111/111! times W=sum|Re w_n|+|Im w_n|, multiplied by 2n+1 for each b_n. Polynomial integration uses integral_-1^1 t^(2m)=2/(2m+1), so neither quadrature convergence nor floating arithmetic is a premise. For n>60, |b_n|≤(2n+1)W. The regular-wave bound

    |J_n(r)|≤|r|^n/(2n+1)!! exp(|r|²/[2(2n+3)])

and J_n'=nJ_n/r−J_(n+1) give the complete value, radial derivative and composed mu-derivative tails added explicitly in the certificate. For the real wall |r|≤8, |r'|≤8 and |P_n'|≤n(n+1)/2. After n=61 the ratio of the radial majorants is bounded geometrically; the program's factors of two dominate the additional polynomial derivative weights. No regular-wave cutoff is interpreted as the actual Herglotz field.

All meridian integrals cover both poles and all azimuths. Split [-1,1] into 512 rational cells of halfwidth 1/512, evaluate Taylor jets of order20 at their rational centers with outward dyadic denominator 2^256, and add complex Cauchy remainders on radius rho=1/64. In that tube |r|>28/5, |r|<8, |P_n(z)|≤(5/4)^n. For the last bound the tube lies inside the Bernstein ellipse with parameter5/4: its minimum support-function excess over the segment [-1,1] is 1/40>1/64; the Legendre Laplace integral then gives |P_n|≤(5/4)^n. The Bernstein derivative bound gives |r(z)−r(mu0)|≤8rho(1+2rho)^7<1/6; |z|≤65/64; the square-root chart satisfies |sqrt(1−z²)|≤33/32 and |sqrt(1−z²)−sqrt(1−mu0²)|≤3/16. The chart need not be analytic at the poles: the axisymmetric Herglotz function is analytic in (r,mu) by its regular series, and the chart is used solely for its modulus bound. Therefore the sum of absolute imaginary Cartesian coordinates of y(z) is <2.

Here is an explicitly branch-free analyticity proof at both poles. Write Y=y3 and T=y.y. Define the solid zonal polynomial Z_n(Y,T)=rho^n P_n(Y/rho), where rho²=T. This is a genuine polynomial, defined without rho by Z_0=1, Z_1=Y and Z_(n+1)=[(2n+1)Y Z_n−n T Z_(n−1)]/(n+1). The regular quotient A_n(T)=J_n(rho)/rho^n is an entire power series in T by the displayed regular series. Therefore each GLOBAL Herglotz term J_n(rho)P_n(Y/rho)=Z_n(Y,T)A_n(T) is entire in (Y,T). For the composed wall, Y=c+r(z)z and T=c²+r(z)²+2cr(z)z are polynomials in z; the finite global sum defining H_w is consequently analytic across z=±1. Its radial derivative is analytic by the same formulas. The finite LOCAL regular sum used by the code is analytic directly because J_n(r(z)) and P_n(z) are analytic; the full local series also converges locally uniformly by its factorial tail. Thus the square roots in the preceding modulus estimate select values only, and never supply the Cauchy analyticity premise.

The pointwise modulus estimate yields |H_w(y(z))|≤4pi W exp(2)<32pi W. The omitted LOCAL regular tail on this tube is at most 8pi W sum_{n≥61}10^n/(2n−1)!!<4pi W: the first term is tiny and subsequent ratio≤10/123. Thus the FINITE regular sum used by jet_regular is bounded by Ki=36pi W on the entire Cauchy circle. Its radial derivative has complete-field bound <96pi W because |omega(z)|<3; the omitted radial tail is <4pi W, hence the finite radial sum is <100pi W<3Ki. This explicitly includes the complex-tube truncation issue; real-axis tails alone would not justify these Cauchy bounds.

The finite outgoing part has a termwise majorant from the displayed inverse powers, |exp(ir)|<2, |P_n|≤(5/4)^n and |1/H_n(6)|. Radial differentiation multiplies each term's majorant by 1+5(m+1)/28. If K is the resulting total bound, the value remainder is K(1/8)^21/(1−1/8); the differentiated jet remainder is 64K(1/8)^20[21−20/8]/(1−1/8)^2. Exact local regular tail bounds are added to the source values and derivatives.

For q^a the code does not assume the trial trace vanishes. If F(mu)=P(r(mu),mu), v_r=partial_r P and s=sqrt(r²+(1−mu²)r'²), then

    partial_nu P=(s/r)v_r−[(1−mu²)r'/(rs)]F'(mu).       (4.1)

The same formula is used for W. This retains the tangential residual. Each complete cell encloses q^a,t^a, the density |Re(q^at^a)|, their squared norms and area element r s. Upper cell integrals are multiplied by the exact cell length and 2pi. Thus the L1 bound covers every wall point and all real controls, not only the chosen quadrature or optimizer basis.

The exact trial far-field pairing is computed independently by finite polynomial integration with the full translation phases exp[ic_j(1−mu)], including their Taylor remainders. Pi is enclosed by the Machin arctangent formula with alternating-series error. Every carrying arithmetic operation is integer/Fraction outward arithmetic. The executed decimal_binding_check.py compares all696 source decimal tokens against a Fraction JSON decoder and proves that Fraction(str(parsed_value)), as used in the certificate, equals every original exact decimal token. TAIL_INEQUALITIES.json independently checks the displayed rational tail and complex-tube inequalities. Floating enclosure values in JSON are display values only; exact integer numerators and denominator 2^256 carry the enclosures.

Output semantics are one-sided where stated: the raw `density_L1_sum` is the interval-arithmetic expression "trial density integral plus nonnegative error budget", and only its upper endpoint bounds the actual density L1 sum. Its lower endpoint is not claimed as an actual-density lower bound. FINAL_BOUNDS.json forms an actual lower endpoint by subtracting the product-error upper endpoints from the trial-integral lower endpoints. The raw budget entries enclose a computed lower-bound expression; they are not upper bounds on the actual residual norm. No carrying conclusion uses the invalid interpretation.

## 5. Nonlinear scope and hostile tests

The estimate (2.2) is linear at one actual nonspherical pair. It does not forbid inexact corrections, many small steps, large velocities, an isolated root, higher-order or non-Lipschitz mechanisms. A uniform bound ||nonlinear remainder||≤K H² cannot be assumed for H=max||h||_infinity over all smooth walls: the shape Hessian contains the order-one exterior Dirichlet-to-Neumann operator on hq, so rapidly oscillating h require derivative control. Any future nonlinear bound must specify a stronger norm X and an actual valid neighborhood.

Direct numerical hostile checks in adjoint_probe.py compare (2.1) with independently solved radial constant responses on each complete wall. Both signs, global phase factors, conjugation and 4pi normalization agree to approximately 10^-13; these checks diagnose implementation but are not the proof. The exact certificate must pass independently. Neither a common translation gauge nor a finite matrix cokernel is counted as a new obstruction. The current coefficients lie on several old optimizer box faces, so no feasible direction is asserted merely from an unconstrained Jacobian.

A separate tested nonlinear repair uses the SAME fixed original-plane and Herglotz trial fields on perturbed radial walls, where these finite trials remain defined away from their own interior centers. Exact reciprocity gives <f_new−f_trial,w>=−integral_Gamma_new P_trial partial_nu V_w,new. Substituting the complete adjoint correction yields the rigorous sufficient estimate

    |<f_new−f_trial,w>|
      ≤ ||P_trial||_Gamma_new [||partial_nu W_trial||_Gamma_new
          +8||grad_Gamma_new W_trial||+7||W_trial||].    (5.1)

It does not continue a true field through its material wall. It may certify a finite radial neighborhood once all norms on every moved wall are bounded. The current nonlinear_tube_probe.py is explicitly UNVALIDATED sampling and not such a bound. Even a later finite neighborhood exclusion would remain scoped and would not solve the original uniqueness problem.

## 6. Statement and exact original scaling

The actual 1630-second integer execution completed and is preserved in ADJOINT_CERTIFICATE.json with raw log. Its exact lower numerator is

    22049505717987824330527308342104797529160509773159887916148349377082724735796514 / 2^256

and its complete density upper bound is

    16963685454190385191429697726610620936539370554976370246802223718932086502649916 / 2^256.

The exact witness-norm upper endpoint is

    115792089237316196540199994062290175698737426127889579280033825593417318050511 / 2^256.

These give Re<R,w>>190, sum||Re(q_jt_j)||_L1<150 and ||w||_2<1001/1000. The nonzero density-product errors were included: on the plus wall they are <0.070086 with primal/adjoint L2 normal errors <0.002649 and <0.002354; on the minus wall they are <0.069625 with errors <0.002176 and <0.002105. These decimal upper figures are only readable relaxations of the exact integers in the raw certificate. The actual numerator error from both PDE corrections is <0.000027. No numerical PDE inverse is assumed.

Therefore the selected carrying statement is (2.2) with the exact convenient constants A=190, B=150, N=1001/1000 at the exact walls above, for ALL pairs of real C-infinity normal controls on their COMPLETE walls. In particular at normalized H≤1/2,

    ||R+Jh||_2 > 115000/1001,

and exact complete linear cancellation requires H>19/15. The sharper ratio of the raw certified endpoints is approximately1.299806, while the floating exploratory ratio1.465940 is not claimed as a certified threshold.

Returning to fixed original k,d, choose the rotated same w. The actual numerator is A/k, the density L1 bound remains B because two normal derivatives contribute k² and surface measure contributes k^-2, and the physical normal budget is H_phys. Hence

    ||R_original+J_original h||_2 ≥ (A/k−B H_phys)/N.

The strict bounds actually executed imply an exact first-order cancellation requires H_phys>19/(15k), and H_phys≤1/(2k) implies ||R_original+J_original h||_2>115000/(1001k). This preserves the coefficient-one original plane and full data. It is not a restriction or resolution of either alternative in the original complete theorem.

## 7. Reproduction and first open arrow

Run adjoint_probe.py to reproduce the explicitly unvalidated selection and checks. The carrying ADJOINT_PROBE.json is frozen with SHA256 c642c3c06ac59f96d59256ec0455e2b6544fb745b6239194f604a8b9b3184043. Run adjoint_certificate.py with the installed interpreter, retaining raw logs and exact integer JSON; then run tail_inequalities.py, decimal_binding_check.py and freeze_bounds.py. Complete proof includes this text, all certificate source files and all frozen arrays; no verifier label or unavailable source is a premise. The completed raw certificate SHA256 is b32471096d4e8005852e5a0eccb2021aa484488ba169f458241cde552ff1d0e1. The nonlinear and azimuthal hostile tests are separately labeled and are not dependencies of this linear theorem.

First open physical arrow after a successful scoped linear certificate: realize further nondegenerate actual residual-reducing corrections with a uniform stronger-norm cost and nonlinear remainder, or close a rigorously different physical mechanism. The original arbitrary-smooth-obstacle fixed-plane problem remains UNRESOLVED.


# Packet component: ADJOINT_PROBE.json

SHA256: c642c3c06ac59f96d59256ec0455e2b6544fb745b6239194f604a8b9b3184043


```json
{
  "status": "UNVALIDATED",
  "M": 72,
  "Q": 240,
  "NW": 24,
  "w_coefficients": [
    [
      -0.04673808847149277,
      0.0379392677568404
    ],
    [
      0.05467923750691232,
      -0.1167638911055579
    ],
    [
      0.07263888039018432,
      0.043901623375527
    ],
    [
      0.0848557388739996,
      0.19629166285956148
    ],
    [
      -0.38202059569934455,
      0.17579478318495192
    ],
    [
      -0.27028797621082346,
      -0.40880470065922186
    ],
    [
      0.25263109921831545,
      -0.3233327813038509
    ],
    [
      0.2860480412074201,
      0.0650432391491622
    ],
    [
      0.08089713984047252,
      0.16416899945568691
    ],
    [
      -0.018549738004191758,
      0.07060242934749904
    ],
    [
      -0.01681421921336628,
      0.004039913537912704
    ],
    [
      -0.002818533454814423,
      -0.005690915226602329
    ],
    [
      0.0005867223956437439,
      -0.0016837291515398151
    ],
    [
      0.00030505597097168444,
      -4.4913595417871917e-05
    ],
    [
      3.603787421192103e-05,
      6.840210630217191e-05
    ],
    [
      -6.348407088048931e-06,
      1.4467963817166255e-05
    ],
    [
      -2.625753687701559e-06,
      8.166947749825587e-08
    ],
    [
      -2.2193528092321431e-07,
      -4.4029425323680156e-07
    ],
    [
      4.392753594701369e-08,
      -6.566954386841544e-08
    ],
    [
      1.1531487436254716e-08,
      1.7719171875143042e-09
    ],
    [
      5.241667958940023e-10,
      1.60189280975536e-09
    ],
    [
      -1.5708870838454277e-10,
      1.619820909581115e-10
    ],
    [
      -2.790208560587835e-11,
      -8.555589703059601e-12
    ],
    [
      -6.39678684253697e-13,
      -3.585561339301779e-12
    ],
    [
      3.4806372642351115e-13,
      -2.5859144044710395e-13
    ]
  ],
  "residual_norm": 190.42327482006064,
  "w_norm": 1.0,
  "real_pairing": 190.4232748200606,
  "shapes": [
    {
      "side": "plus",
      "center_z": 2.0,
      "beta": [
        -0.03787222063511271,
        0.8769244502230195,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        -0.2
      ],
      "forward_coefficients": [
        [
          -0.0074953015105317,
          -0.01811034531133624
        ],
        [
          0.14268393778193872,
          0.5190168147322086
        ],
        [
          -0.34208360208998057,
          0.061572673369938366
        ],
        [
          0.045287812872003355,
          0.8109717919642947
        ],
        [
          -1.6535891532110583,
          0.1175950134059757
        ],
        [
          -0.17166086956850002,
          -1.749542619027639
        ],
        [
          1.3758724963122715,
          -0.031604891949717044
        ],
        [
          -0.19089330822595083,
          0.7872718304553757
        ],
        [
          -0.2688667577420021,
          -0.24876689636557114
        ],
        [
          0.15724312538970575,
          0.008213713337993282
        ],
        [
          -0.08759482514081032,
          0.04430420530975784
        ],
        [
          0.02817249707225434,
          -0.06686309342928878
        ],
        [
          0.01772769349487697,
          0.045980181843980526
        ],
        [
          -0.02769808310252323,
          -0.013688898976229928
        ],
        [
          0.01848716960203285,
          -0.0048779389512205095
        ],
        [
          -0.0070377508410466635,
          0.010022263845150743
        ],
        [
          -0.0005990517940425822,
          -0.008048807618556746
        ],
        [
          0.0036251579937330936,
          0.003873651846591003
        ],
        [
          -0.00340171050228574,
          -0.00046832933139059825
        ],
        [
          0.001885306120197672,
          -0.0011658013085570286
        ],
        [
          -0.0004665103924414488,
          0.0013715064520522086
        ],
        [
          -0.00032489451496529734,
          -0.0008976240650891462
        ],
        [
          0.0005301481223004412,
          0.0003318453081474244
        ],
        [
          -0.0004038579733735681,
          4.356697193435409e-05
        ],
        [
          0.0001874728234911282,
          -0.0001863636808740062
        ],
        [
          -1.980540681473743e-05,
          0.00017269767168781995
        ],
        [
          -5.9928405672477076e-05,
          -9.792377998378285e-05
        ],
        [
          7.03497841350721e-05,
          2.694678647890042e-05
        ],
        [
          -4.70005550910773e-05,
          1.4200466198159622e-05
        ],
        [
          1.8423850930220217e-05,
          -2.6287670371852604e-05
        ],
        [
          1.1263448951042327e-06,
          2.1147328931136536e-05
        ],
        [
          -9.113597898727333e-06,
          -1.0635195903246696e-05
        ],
        [
          8.997649471796887e-06,
          1.938925050278008e-06
        ],
        [
          -5.438593795764225e-06,
          2.5733010597442757e-06
        ],
        [
          1.7835574143787208e-06,
          -3.5218899355375975e-06
        ],
        [
          4.9078654762351e-07,
          2.5640615751685267e-06
        ],
        [
          -1.2858059949019454e-06,
          -1.1551680755110905e-06
        ],
        [
          1.1332270869005131e-06,
          9.750663410068318e-08
        ],
        [
          -6.295753977427722e-07,
          3.989690020579868e-07
        ],
        [
          1.6826436888194298e-07,
          -4.6068278865646316e-07
        ],
        [
          9.693324031104255e-08,
          3.1016140952734444e-07
        ],
        [
          -1.7501627329550912e-07,
          -1.2550540980408214e-07
        ],
        [
          1.4185472834014775e-07,
          -3.0073265750910063e-09
        ],
        [
          -7.306989835363449e-08,
          5.7810143945530004e-08
        ],
        [
          1.514087153203792e-08,
          -5.9560293851105716e-08
        ],
        [
          1.5902656478715404e-08,
          3.755445845944537e-08
        ],
        [
          -2.3376152338775214e-08,
          -1.3614978270625102e-08
        ],
        [
          1.7725746874063133e-08,
          -2.0276341922969914e-09
        ],
        [
          -8.506351826377167e-09,
          8.087217083377086e-09
        ],
        [
          1.2405403192452958e-09,
          -7.657210858906492e-09
        ],
        [
          2.4081278055376695e-09,
          4.557575359026693e-09
        ],
        [
          -3.0898078563765693e-09,
          -1.4701520858626586e-09
        ],
        [
          2.2157039637445155e-09,
          -4.3923059515681236e-10
        ],
        [
          -9.927958933270559e-10,
          1.1088017398367003e-09
        ],
        [
          8.085099292298207e-11,
          -9.819773202679416e-10
        ],
        [
          3.4948679936958266e-10,
          5.545513571165188e-10
        ],
        [
          -4.05939687020962e-10,
          -1.5729656405568057e-10
        ],
        [
          2.7715976380305186e-10,
          -7.641832353013262e-11
        ],
        [
          -1.1585640287155277e-10,
          1.5005207735270143e-10
        ],
        [
          1.288375155622929e-12,
          -1.2565631491885499e-10
        ],
        [
          4.9414792768828114e-11,
          6.750278361295634e-11
        ],
        [
          -5.2866069714893946e-11,
          -1.6554345175037742e-11
        ],
        [
          3.426271859784449e-11,
          -1.1939635006405232e-11
        ],
        [
          -1.3089621037218169e-11,
          1.9805045557099024e-11
        ],
        [
          -1.058444246202435e-12,
          -1.5699294659095862e-11
        ],
        [
          6.636937158386995e-12,
          8.000457669058956e-12
        ],
        [
          -6.310819915584934e-12,
          -1.749420718914734e-12
        ],
        [
          3.6185135438277775e-12,
          -1.4461339156047247e-12
        ],
        [
          -1.0858855589595292e-12,
          2.129284610412696e-12
        ],
        [
          -2.69931735712362e-13,
          -1.5599430788464053e-12
        ],
        [
          5.609941788426992e-13,
          7.739925538411728e-13
        ],
        [
          -3.4984239453978095e-13,
          -2.550929870696112e-13
        ],
        [
          1.0647920804244791e-13,
          4.359185085462999e-14
        ]
      ],
      "adjoint_coefficients": [
        [
          -0.003964109766770046,
          0.0026181352320557095
        ],
        [
          0.17725895630939434,
          0.11665929348418257
        ],
        [
          -0.11844276061875882,
          0.031073502108830305
        ],
        [
          -0.09138922495726337,
          0.13164597953544374
        ],
        [
          0.3526173682658486,
          -0.059972824135123684
        ],
        [
          -0.7326877513780014,
          -0.14602369645659122
        ],
        [
          0.6450150633902471,
          0.22084233091977998
        ],
        [
          -0.3477616007987106,
          -0.19187544186905192
        ],
        [
          0.09940770526639829,
          0.13896229333444166
        ],
        [
          0.03057959892782629,
          -0.07250728577451607
        ],
        [
          -0.07497992442152512,
          0.018596070341932627
        ],
        [
          0.06834888865324512,
          0.01428540103793725
        ],
        [
          -0.04011180198762991,
          -0.02454498321293565
        ],
        [
          0.012654415481326606,
          0.019802819578850994
        ],
        [
          0.004191561238531122,
          -0.010006493856055891
        ],
        [
          -0.010135252477895379,
          0.0016831107313477506
        ],
        [
          0.009052061875028434,
          0.0028023224385004116
        ],
        [
          -0.00523295900616393,
          -0.0038213252133570026
        ],
        [
          0.0016053208211891828,
          0.002857633734806911
        ],
        [
          0.0005951497967359415,
          -0.0013480495257789358
        ],
        [
          -0.0013491537770763346,
          0.00015706867547867308
        ],
        [
          0.001184160829103093,
          0.00044248786890331115
        ],
        [
          -0.0006736970965503815,
          -0.0005494658162673139
        ],
        [
          0.00019929500478152527,
          0.0003934907543814895
        ],
        [
          8.371806209320489e-05,
          -0.0001768977481656647
        ],
        [
          -0.0001775763477152481,
          1.367410737107447e-05
        ],
        [
          0.00015328083525965522,
          6.477615841051805e-05
        ],
        [
          -8.587893007669611e-05,
          -7.595898937311765e-05
        ],
        [
          2.4412871880431455e-05,
          5.280157455482896e-05
        ],
        [
          1.1696830954846013e-05,
          -2.2854829019242213e-05
        ],
        [
          -2.3275083004535506e-05,
          9.85946167018185e-07
        ],
        [
          1.9762900983077664e-05,
          9.15483834235876e-06
        ],
        [
          -1.0903168924289432e-05,
          -1.029273393413921e-05
        ],
        [
          2.9662002746805592e-06,
          6.988220084920273e-06
        ],
        [
          1.6275242114053367e-06,
          -2.9260811798192975e-06
        ],
        [
          -3.0488286486761577e-06,
          3.142467391134459e-08
        ],
        [
          2.546711448714396e-06,
          1.270268089379975e-06
        ],
        [
          -1.3830014160568143e-06,
          -1.3799320707862962e-06
        ],
        [
          3.583747492639651e-07,
          9.180013568747646e-07
        ],
        [
          2.2584051794858504e-07,
          -3.7259280432016256e-07
        ],
        [
          -3.997894242866701e-07,
          -8.048241409032607e-09
        ],
        [
          3.285305834638666e-07,
          1.7445301975507672e-07
        ],
        [
          -1.7553011014997855e-07,
          -1.839401250450212e-07
        ],
        [
          4.3092855817519756e-08,
          1.2010737868673572e-07
        ],
        [
          3.12765287664048e-08,
          -4.7282561696346e-08
        ],
        [
          -5.251642199002089e-08,
          -2.59569883025773e-09
        ],
        [
          4.2456992864348734e-08,
          2.3815995075637913e-08
        ],
        [
          -2.2306538439175328e-08,
          -2.4442898861114297e-08
        ],
        [
          5.156374394795003e-09,
          1.5681370678416992e-08
        ],
        [
          4.324895877665099e-09,
          -5.986337774742615e-09
        ],
        [
          -6.912462100638551e-09,
          -5.37995206091757e-10
        ],
        [
          5.4981013129030074e-09,
          3.2397865893976524e-09
        ],
        [
          -2.8389725896611007e-09,
          -3.2429885508213227e-09
        ],
        [
          6.13392734323991e-10,
          2.0452415807938145e-09
        ],
        [
          5.97378140008471e-10,
          -7.564565861161099e-10
        ],
        [
          -9.116924503395471e-10,
          -9.623695520945188e-11
        ],
        [
          7.133435706767914e-10,
          4.397004797368563e-10
        ],
        [
          -3.616152905056389e-10,
          -4.2970069270052834e-10
        ],
        [
          7.216728700407673e-11,
          2.662349769389009e-10
        ],
        [
          8.256610189015066e-11,
          -9.50649782016835e-11
        ],
        [
          -1.2032017512321117e-10,
          -1.6062767094077835e-11
        ],
        [
          9.225160399711282e-11,
          5.922143463184619e-11
        ],
        [
          -4.5469949457501256e-11,
          -5.61305825180474e-11
        ],
        [
          7.895962574103254e-12,
          3.37436800326872e-11
        ],
        [
          1.1449045953091856e-11,
          -1.1347389782774879e-11
        ],
        [
          -1.5388337452824627e-11,
          -2.452499857653844e-12
        ],
        [
          1.1063651255313252e-11,
          7.163482699797593e-12
        ],
        [
          -4.891950608018626e-12,
          -6.1802680141539314e-12
        ],
        [
          4.733310712798468e-13,
          3.317586646764904e-12
        ],
        [
          1.3471590230991902e-12,
          -9.866292645544587e-13
        ],
        [
          -1.3505203729673553e-12,
          -8.86097002997372e-14
        ],
        [
          7.100213033337006e-13,
          2.527227941725595e-13
        ],
        [
          -1.9645600007497586e-13,
          -1.0646520758969969e-13
        ]
      ],
      "adjoint_wall_sample_max": 4.227007483726119e-13,
      "density_L1": 27.52173821219151,
      "density_L2": 2.7761480916834236,
      "physical_q_L2": 20.59152112293581,
      "adjoint_q_L2": 7.528290597426177,
      "radial_constant_direct_pairing": -17.26856856145716,
      "radial_constant_adjoint_pairing": -17.26856856145722,
      "duality_discrepancy": 6.039613253960852e-14
    },
    {
      "side": "minus",
      "center_z": -2.0,
      "beta": [
        -0.2,
        0.6123484839476737,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        -0.2,
        1.6397690588037537,
        1.8
      ],
      "forward_coefficients": [
        [
          0.03605967019417782,
          -0.024709077606105315
        ],
        [
          0.04856558880677555,
          0.5530897845979212
        ],
        [
          -0.22040150926742946,
          0.009071733468557384
        ],
        [
          -0.08452437555325583,
          0.9449049105902095
        ],
        [
          -1.7053552273291577,
          -0.07630856218905982
        ],
        [
          -0.022721868320658672,
          -1.7716785755381728
        ],
        [
          1.411778588587605,
          -0.013247053046054443
        ],
        [
          -0.004353679424106784,
          0.8599075314489129
        ],
        [
          -0.3130794552846511,
          0.09612392200895867
        ],
        [
          -0.15612468071306973,
          0.12921543381718892
        ],
        [
          -0.3503613885049455,
          -0.010039676146931822
        ],
        [
          -0.20685914894089283,
          -0.23598489861808453
        ],
        [
          -0.06315362298443469,
          -0.22991662455553621
        ],
        [
          0.03740335271148029,
          -0.2292189529004428
        ],
        [
          0.1452169018134747,
          -0.15088778930325605
        ],
        [
          0.16593902037233657,
          -0.04528088209921888
        ],
        [
          0.14887017778059763,
          0.03148985376352549
        ],
        [
          0.10299998637281754,
          0.09062242013044
        ],
        [
          0.041240979403383976,
          0.10985034990291824
        ],
        [
          -0.00924030472130286,
          0.09932716257255925
        ],
        [
          -0.044905294670375705,
          0.07160058268419492
        ],
        [
          -0.06034680817835571,
          0.035301554297020914
        ],
        [
          -0.057891195362768495,
          0.0029167528312869584
        ],
        [
          -0.04436523858733863,
          -0.020496039511377236
        ],
        [
          -0.02537199223514457,
          -0.03262514756766856
        ],
        [
          -0.007012115296997517,
          -0.03414041170549489
        ],
        [
          0.0070943567775534596,
          -0.028304471056884262
        ],
        [
          0.015401556601756525,
          -0.018502816609414753
        ],
        [
          0.017930866541624735,
          -0.00806220630655712
        ],
        [
          0.016061165939590998,
          0.0006611938456708975
        ],
        [
          0.011559637008295322,
          0.006474183760794766
        ],
        [
          0.006186319939972381,
          0.009118644322438193
        ],
        [
          0.001316214327214452,
          0.009102063190058903
        ],
        [
          -0.002245079673111964,
          0.007292971261405136
        ],
        [
          -0.004207664852959124,
          0.004635507988591985
        ],
        [
          -0.004704899777753879,
          0.0019381029053940732
        ],
        [
          -0.0041187755844270995,
          -0.00025501500935940196
        ],
        [
          -0.002919637143634972,
          -0.0016774866285811222
        ],
        [
          -0.0015456433909736417,
          -0.00230479323363928
        ],
        [
          -0.0003231714009821807,
          -0.0022777675852576904
        ],
        [
          0.0005591278461847845,
          -0.0018184267267571971
        ],
        [
          0.0010420437572170305,
          -0.0011599162143840478
        ],
        [
          0.0011643505538497562,
          -0.0004962286312129762
        ],
        [
          0.0010220364917947293,
          4.244847750273371e-05
        ],
        [
          0.0007306018751778513,
          0.0003937372929104374
        ],
        [
          0.00039585516027907487,
          0.0005525261803788291
        ],
        [
          9.660450534983525e-05,
          0.0005525930229562159
        ],
        [
          -0.00012153148758362105,
          0.0004470128760110894
        ],
        [
          -0.00024382219178784525,
          0.00029136856932446834
        ],
        [
          -0.0002788432042614989,
          0.0001321674445915658
        ],
        [
          -0.00024897056054611663,
          9.50112533848274e-07
        ],
        [
          -0.00018140804207378595,
          -8.673490392257598e-05
        ],
        [
          -0.00010131555537814518,
          -0.00012890942159335687
        ],
        [
          -2.7670278461225152e-05,
          -0.00013295137002586978
        ],
        [
          2.827159883541894e-05,
          -0.00011100148270808142
        ],
        [
          6.248372456493225e-05,
          -7.600296191570751e-05
        ],
        [
          7.643355521941728e-05,
          -3.892921335052377e-05
        ],
        [
          7.48633639044851e-05,
          -7.334110830159568e-06
        ],
        [
          6.369148686778228e-05,
          1.493445400343111e-05
        ],
        [
          4.841670521446881e-05,
          2.7190571603993466e-05
        ],
        [
          3.31796859795863e-05,
          3.092134729787571e-05
        ],
        [
          2.0450551769887456e-05,
          2.8700830101910498e-05
        ],
        [
          1.1188936480233704e-05,
          2.326353049777346e-05
        ],
        [
          5.27053590843679e-06,
          1.6878874211304204e-05
        ],
        [
          1.983854056544973e-06,
          1.1058593392024465e-05
        ],
        [
          4.525752448014979e-07,
          6.544939770848739e-06
        ],
        [
          -8.982978358675972e-08,
          3.479408460309725e-06
        ],
        [
          -1.8065204503335597e-07,
          1.6424504131192266e-06
        ],
        [
          -1.2591438538026403e-07,
          6.755378759643741e-07
        ],
        [
          -6.041412434152815e-08,
          2.3483605421540404e-07
        ],
        [
          -2.126755311209893e-08,
          6.553151752376792e-08
        ],
        [
          -5.192057014382896e-09,
          1.3290886810982368e-08
        ],
        [
          -6.875682633347085e-10,
          1.502292190709838e-09
        ]
      ],
      "adjoint_coefficients": [
        [
          -0.08789833681163857,
          -0.005959623178554835
        ],
        [
          0.12434133887857536,
          -0.08302134435668092
        ],
        [
          -0.0815236907826451,
          -0.04791762780575514
        ],
        [
          -0.6355179203943296,
          -0.3373790719119424
        ],
        [
          0.642718877601634,
          0.6264698890703718
        ],
        [
          -0.07183588636945908,
          -0.550961203261054
        ],
        [
          -0.04431111164884801,
          0.15615041980833017
        ],
        [
          -0.019868988736386168,
          -0.14371430035864255
        ],
        [
          -0.10771170485000224,
          0.037611376894984984
        ],
        [
          -0.011416442209524136,
          0.03064561718130785
        ],
        [
          -0.030426627693265866,
          0.015568510699564051
        ],
        [
          -0.006054603504068429,
          0.03469673153298447
        ],
        [
          0.005040202513294927,
          0.011711069170280095
        ],
        [
          0.0022504186320390146,
          0.010228277050489287
        ],
        [
          0.008590112124864605,
          0.004465275084384878
        ],
        [
          0.006064318870105416,
          -0.0017440760038104548
        ],
        [
          0.005510594978013422,
          -0.002073454197543594
        ],
        [
          0.004867768785068094,
          -0.004133482734680448
        ],
        [
          0.003062181050839091,
          -0.003936841754520188
        ],
        [
          0.0022837700986410208,
          -0.003360076555201905
        ],
        [
          0.0010731091328481086,
          -0.002834034860329606
        ],
        [
          0.00016335751071190534,
          -0.0018239065192679014
        ],
        [
          -0.0004764451593801239,
          -0.001081353064449894
        ],
        [
          -0.0009794433075446026,
          -0.00036122834214911476
        ],
        [
          -0.0011486319541452674,
          0.00020071089575499803
        ],
        [
          -0.0011344974762342453,
          0.0005400932068144462
        ],
        [
          -0.000947391598469875,
          0.0007320201763621269
        ],
        [
          -0.0006561027346111443,
          0.0007475716062782054
        ],
        [
          -0.00034917730316934813,
          0.0006509983956702781
        ],
        [
          -6.707140778498478e-05,
          0.00048465223089813494
        ],
        [
          0.0001426187372327089,
          0.0002881552018325949
        ],
        [
          0.0002668470411775802,
          0.00010592031052841584
        ],
        [
          0.00030953381298750107,
          -4.071206191539634e-05
        ],
        [
          0.00028546865600104275,
          -0.00013690866964741205
        ],
        [
          0.0002196809982432254,
          -0.00018150192372386897
        ],
        [
          0.0001355628954554527,
          -0.00018271445375557416
        ],
        [
          5.356723884105045e-05,
          -0.00015265990126091708
        ],
        [
          -1.2347713601235823e-05,
          -0.00010603280840359393
        ],
        [
          -5.5568422941843806e-05,
          -5.5660934296839695e-05
        ],
        [
          -7.532444232962968e-05,
          -1.129224847179927e-05
        ],
        [
          -7.544912936599397e-05,
          2.1208140737677833e-05
        ],
        [
          -6.207560636208355e-05,
          3.990665536188601e-05
        ],
        [
          -4.1850170792675156e-05,
          4.579651963203153e-05
        ],
        [
          -2.059514585078668e-05,
          4.184001329858256e-05
        ],
        [
          -2.457133686159848e-06,
          3.1811870957760724e-05
        ],
        [
          1.0286235794424452e-05,
          1.9376335762931268e-05
        ],
        [
          1.7064865210586794e-05,
          7.488433987660672e-06
        ],
        [
          1.85744640029807e-05,
          -1.9268993196539326e-06
        ],
        [
          1.6240440104963785e-05,
          -7.987408467450508e-06
        ],
        [
          1.1727505540156e-05,
          -1.0685480850708799e-05
        ],
        [
          6.554770918531928e-06,
          -1.0613770052922347e-05
        ],
        [
          1.8656862157106804e-06,
          -8.666199893607725e-06
        ],
        [
          -1.6597287472675135e-06,
          -5.7823836690067795e-06
        ],
        [
          -3.7789877866648837e-06,
          -2.7630355151393562e-06
        ],
        [
          -4.5875314076244935e-06,
          -1.7069196652446675e-07
        ],
        [
          -4.38914403742053e-06,
          1.6939353164538864e-06
        ],
        [
          -3.569133126607763e-06,
          2.759928584951594e-06
        ],
        [
          -2.493702588083117e-06,
          3.121602358688021e-06
        ],
        [
          -1.4463095063351e-06,
          2.9645271866580433e-06
        ],
        [
          -6.013719933189149e-07,
          2.4990857093177573e-06
        ],
        [
          -2.8721707998611832e-08,
          1.9120880037278216e-06
        ],
        [
          2.820996115583089e-07,
          1.3400971882266936e-06
        ],
        [
          3.8922378598190495e-07,
          8.624646941440226e-07
        ],
        [
          3.673454920729163e-07,
          5.087013041059023e-07
        ],
        [
          2.846145586430546e-07,
          2.73407217740815e-07
        ],
        [
          1.901060901587961e-07,
          1.3260717608455995e-07
        ],
        [
          1.1102664873297046e-07,
          5.719081642349056e-08
        ],
        [
          5.659849843503935e-08,
          2.1450789536005543e-08
        ],
        [
          2.485025898862756e-08,
          6.7574632498160335e-09
        ],
        [
          9.147758629635034e-09,
          1.6842528042170967e-09
        ],
        [
          2.6881764438863546e-09,
          2.9403675494021844e-10
        ],
        [
          5.723069070413077e-10,
          2.459092358115771e-11
        ],
        [
          6.780257032558855e-11,
          -1.2310830383482614e-12
        ]
      ],
      "adjoint_wall_sample_max": 1.714637006793723e-12,
      "density_L1": 102.37663372068558,
      "density_L2": 6.764233487984398,
      "physical_q_L2": 20.84410118263049,
      "adjoint_q_L2": 11.233249938840542,
      "radial_constant_direct_pairing": 46.109881465784895,
      "radial_constant_adjoint_pairing": 46.10988146578491,
      "duality_discrepancy": 1.4210854715202004e-14
    }
  ],
  "density_L1_sum": 129.8983719328771,
  "density_L2_sum": 9.540381579667821,
  "linear_exact_cancellation_normal_Linf_cost_lower": 1.4659404270167358,
  "budget_bounds": [
    {
      "H": 0.05,
      "lower_L2": 183.92835622341676,
      "ratio_R": 0.9658922019759337,
      "max_admissible_K_if_X_budget_equals_H": 73571.34248936668
    },
    {
      "H": 0.1,
      "lower_L2": 177.4334376267729,
      "ratio_R": 0.9317844039518677,
      "max_admissible_K_if_X_budget_equals_H": 17743.343762677287
    },
    {
      "H": 0.25,
      "lower_L2": 157.94868183684133,
      "ratio_R": 0.8294610098796694,
      "max_admissible_K_if_X_budget_equals_H": 2527.1789093894613
    },
    {
      "H": 0.5,
      "lower_L2": 125.47408885362206,
      "ratio_R": 0.6589220197593392,
      "max_admissible_K_if_X_budget_equals_H": 501.89635541448826
    },
    {
      "H": 1,
      "lower_L2": 60.524902887183515,
      "ratio_R": 0.3178440395186784,
      "max_admissible_K_if_X_budget_equals_H": 60.524902887183515
    }
  ],
  "elapsed_seconds": 0.8957104682922363
}
```


# Packet component: interval_primitives.py

SHA256: fb7ae5cf8060a7905384a11033dc1892f0736a8e23f1507a75a5be0880a80c4f


```python
# Derived from phase074 exact dyadic arithmetic and Taylor-jet implementation; all new outputs A3.
# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=256;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r

# Standalone whole-boundary verification of exact decimal-rational trial fields.
from fractions import Fraction
NJ=20;CELLS=512;RHO=I.rat(1,64)
# Historical source loading removed; standalone interval primitives only.
def dec(v):
 f=Fraction(str(v));return I.rat(f.numerator,f.denominator)
def crabs(c):return c.r.abs()+c.i.abs()
def jzero():return [C() for _ in range(NJ+1)]
def jc(c):r=jzero();r[0]=cc(c);return r
def ja(a,b):return [x+y for x,y in zip(a,b)]
def js(a,c):return [x*c for x in a]
def jm(a,b):return [sum((a[j]*b[n-j] for j in range(n+1)),C()) for n in range(NJ+1)]
def ji(a):
 b=jzero();b[0]=C(1)/a[0]
 for n in range(1,NJ+1):b[n]=-sum((a[j]*b[n-j] for j in range(1,n+1)),C())/a[0]
 return b
def exp_ireal(q):
 term=C(1);s=C(1)
 for m in range(1,121):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # |q|<10 at every real center; absolute tail <=3^10*10^121/121!
 tail=I.rat(3**10*10**121,math.factorial(121))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def je(a):
 if a[0].r.l!=0 or a[0].r.h!=0:raise ValueError('exponent constant is not pure imaginary')
 b=jzero();b[0]=exp_ireal(a[0].i)
 for n in range(1,NJ+1):b[n]=sum((a[j]*j*b[n-j] for j in range(1,n+1)),C()).scale(I.rat(1,n))
 return b
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw
def radial_jet(pw,x0):
 return [C(sum((pw[m]*math.comb(m,j)*power(x0,m-j) for m in range(j,9)),I())) if j<=8 else C() for j in range(NJ+1)]
def power(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def cauchy_bound(co,h):
 # Every radius graph in beta box[-.2,1.8] has |r(z)|>28/5 on the rho tube.
 # |exp(ir)|,|exp(ir z)|<2 and |P_n(z)|<=(5/4)^n there.
 K=I(2)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K

```


# Packet component: adjoint_certificate.py

SHA256: 219d5ee9cb7c367458629ff4245f2da989fbfcc664444ec179597271c0f64f0e


```python
"""Exact outward integer certificate for the frozen GLOBAL polynomial witness.
Run uses only standard library. No floating numerical claim is a premise.
"""
import json, math, time
from pathlib import Path
import interval_primitives as z
from interval_primitives import I,C,ii,cc,cip,dec,crabs,padd,pscale,pmul,integ,pcomb,jc,ja,js,jm,ji,je,jzero,power,radial_power,radial_jet,hconstants,odddf,S,P,NJ
O=Path(__file__).resolve().parent
src=json.loads((O/'ADJOINT_PROBE.json').read_text())
CELLS=512;NL=60

def atan_inv(n):
 a=I()
 for m in range(160):a=a+I.rat((-1)**m,(2*m+1)*n**(2*m+1))
 return a.enlarge(I.rat(1,321*n**321))
PI=16*atan_inv(5)-4*atan_inv(239)
def ephase(c,NT=110):
 return [cip(-n).scale(I.rat(c**n,math.factorial(n))) for n in range(NT+1)]
def pleg(N):
 p=[[C(1)],[C(),C(1)]]
 for n in range(1,N):p.append(pscale(padd([C()]+pscale(p[-1],C(2*n+1)),pscale(p[-2],C(-n))),C(I.rat(1,n+1))))
 return p[:N+1]
LP=pleg(max(NL,len(src['w_coefficients'])-1))
wc=[C(dec(a),dec(b)) for a,b in src['w_coefficients']]
W=sum((crabs(w) for w in wc),I())
wp=pcomb(LP[:len(wc)],wc)
wnorm2=4*PI*sum(((w.r.sq()+w.i.sq())*I.rat(1,2*n+1) for n,w in enumerate(wc)),I())
wnorm=wnorm2.sqrt()

def translate(c):
 # Conjugate global density times exp(-i c mu), projected exactly through a
 # finite exponential Taylor polynomial plus explicit integral remainder.
 poly=pmul(ephase(c),[v.conj() for v in wp])
 tail=I.rat(9*2**111,math.factorial(111))*W
 out=[]
 for n,p in enumerate(LP):
  v=integ(pmul(poly,p)).scale(I.rat(2*n+1,2))
  er=tail*(2*n+1)
  out.append(C(v.r.enlarge(er),v.i.enlarge(er)))
 return out

def hrad_cauchy(co):
 k=I()
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):
   pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  k=k+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return k

def jet_eval(jet,delta,rem,deriv=False):
 if deriv:
  v=jet[1];rad=sum((crabs(jet[n])*n*power(delta,n-1) for n in range(2,NJ+1)),I())+rem
 else:
  v=jet[0];rad=sum((crabs(jet[n])*power(delta,n) for n in range(1,NJ+1)),I())+rem
 return C(v.r.enlarge(rad),v.i.enlarge(rad))

def jet_out_and_rad(rj,xj,co,hc):
 invr=ji(rj);ei=je(js(rj,C(0,1)))
 hh=[js(jm(ei,invr),C(0,-1)),js(jm(ei,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1))]
 pp=[jc(1),xj]
 val=jzero();rad=jzero()
 for n in range(len(co)):
  if n>=2:
   hh.append(ja(js(jm(invr,hh[-1]),2*n-1),js(hh[-2],-1)))
   pp.append(js(ja(js(jm(xj,pp[-1]),2*n-1),js(pp[-2],-(n-1))),I.rat(1,n)))
  der=ja(js(hh[0],C(0,1)),js(jm(invr,hh[0]),-1)) if n==0 else ja(hh[n-1],js(jm(invr,hh[n]),-(n+1)))
  val=ja(val,js(jm(hh[n],pp[n]),co[n]/hc[n]));rad=ja(rad,js(jm(der,pp[n]),co[n]/hc[n]))
 return val,rad,pp

def jet_regular(rj,xj,b):
 invr=ji(rj);ep=je(js(rj,C(0,1)));em=je(js(rj,C(0,-1)))
 sin=js(ja(ep,js(em,-1)),C(0,I.rat(-1,2)));cos=js(ja(ep,em),I.rat(1,2))
 jj=[jm(sin,invr),ja(jm(sin,jm(invr,invr)),js(jm(cos,invr),-1))]
 pp=[jc(1),xj];val=jzero();rad=jzero()
 for n in range(len(b)):
  if n>=2:
   jj.append(ja(js(jm(invr,jj[-1]),2*n-1),js(jj[-2],-1)))
   pp.append(js(ja(js(jm(xj,pp[-1]),2*n-1),js(pp[-2],-(n-1))),I.rat(1,n)))
  der=js(jj[1],-1) if n==0 else ja(jj[n-1],js(jm(invr,jj[n]),-(n+1)))
  factor=cip(-n)*b[n]*4*PI
  val=ja(val,js(jm(jj[n],pp[n]),factor));rad=ja(rad,js(jm(der,pp[n]),factor))
 return val,rad

def complex_pairing():
 value=C()
 for sg,sh in zip([1,-1],src['shapes']):
  co=[C(dec(a),dec(b)) for a,b in sh['forward_coefficients']];hc=hconstants(len(co)-1)
  fp=pcomb(pleg(len(co)-1),[v*cip(-n-1)/hc[n] for n,v in enumerate(co)])
  c=int(sh['center_z']); integrand=pmul(pmul(fp,[v.conj() for v in wp]),ephase(c))
  value=value+integ(integrand)*z.expi(c)*sg*8*PI*PI
  # all factors finite; exponential integral error times crude polynomial sup.
  F=sum((crabs(v/hc[n]) for n,v in enumerate(co)),I())
  er=I.rat(9*2**111,math.factorial(111))*F*W*16*PI*PI
  value=C(value.r.enlarge(er),value.i.enlarge(er))
 return value.r

def run():
 start=time.time();records=[];B=I();pair=complex_pairing()
 ratio=I.rat(64,CELLS);delta=I.rat(1,CELLS)
 # Global analytic regular-wave tail after NL=60 on real radius<=8.
 n0=NL+1
 tt=I.rat((2*n0+1)*8**n0,odddf(2*n0+1))*2*4*PI*W
 tailv=tt/(1-I.rat(8,2*n0+1))
 # Composed mu derivative: |r'|<=8, |P_n'|<=n(n+1)/2.
 taild=tailv*(I.rat(8*(n0+2),5)+n0*(n0+1)) * 2
 tailrad=tailv*I.rat(n0+3,5)*2
 for sh in src['shapes']:
  beta=[dec(v) for v in sh['beta']];pw=radial_power(beta);c=int(sh['center_z'])
  co=[C(dec(a),dec(b)) for a,b in sh['forward_coefficients']]
  ca=[C(dec(a),dec(b)) for a,b in sh['adjoint_coefficients']]
  hc=hconstants(len(co)-1);bc=translate(c);phase=z.expi(c)
  # |Im y(z)|<2 on 1/64 tube; exact Herglotz bound <=36*pi*W.
  Ki=36*PI*W
  kf=z.cauchy_bound(co,hc);ka=z.cauchy_bound(ca,hc)-2+Ki
  kfr=hrad_cauchy(co)+3;kar=hrad_cauchy(ca)+3*Ki
  def rm(k):return k*power(ratio,NJ+1)/(1-ratio)
  def drm(k):return k*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
  rf,raf,rrf,rra=rm(kf),rm(ka),rm(kfr),rm(kar)
  df,da=drm(kf),drm(ka)
  maxef=maxgf=maxea=maxga=0
  bsum=I();qn2=I();tn2=I()
  for cell in range(CELLS):
   x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
   rj=radial_jet(pw,x0);fo,fr,_=jet_out_and_rad(rj,xj,co,hc)
   ao,ar,_=jet_out_and_rad(rj,xj,ca,hc);ai,air=jet_regular(rj,xj,bc)
   plane=je(js(jm(rj,xj),C(0,1)))
   fj=js(ja(fo,plane),phase);frj=js(ja(fr,js(jm(xj,plane),C(0,1))),phase)
   aj=ja(ao,ai);arj=ja(ar,air)
   ef=jet_eval(fj,delta,rf);gf=jet_eval(fj,delta,df,True)
   ea=jet_eval(aj,delta,raf+tailv);ga=jet_eval(aj,delta,da+taild,True)
   vf=jet_eval(frj,delta,rrf);va=jet_eval(arj,delta,rra+tailrad)
   maxef=max(maxef,crabs(ef).h);maxgf=max(maxgf,crabs(gf).h)
   maxea=max(maxea,crabs(ea).h);maxga=max(maxga,crabs(ga).h)
   xx=I(x0.l-delta.h,x0.h+delta.h,True)
   ri=jet_eval(rj,delta,I()).r;rpi=jet_eval(rj,delta,I(),True).r
   sin2=1-xx.sq();ss=(ri.sq()+sin2*rpi.sq()).sqrt()
   qf=(vf*ss/ri)-(gf*sin2*rpi/(ri*ss))
   qa=(va*ss/ri)-(ga*sin2*rpi/(ri*ss))
   measure=4*PI*delta*ri*ss
   bsum=bsum+measure*(qf*qa).r.abs()
   qn2=qn2+measure*(qf.r.sq()+qf.i.sq());tn2=tn2+measure*(qa.r.sq()+qa.i.sq())
   if cell%64==0:print(json.dumps({'side':sh['side'],'cell':cell,'elapsed':time.time()-start}),flush=True)
  area=(512*PI).sqrt()
  eq=area*(I(0,maxgf,True)*I.rat(40,29)+I(0,maxef,True)*7)
  et=area*(I(0,maxga,True)*I.rat(40,29)+I(0,maxea,True)*7)
  qn=qn2.sqrt();tn=tn2.sqrt()
  berr=eq*tn+et*qn+eq*et
  pairerr=area*I(0,maxef,True)*(tn+et)
  B=B+bsum+berr;pair=pair.enlarge(pairerr)
  rec={'side':sh['side'],'forward_trace_sup':I(0,maxef,True).record(),'forward_trace_deriv_sup':I(0,maxgf,True).record(),'adjoint_trace_sup':I(0,maxea,True).record(),'adjoint_trace_deriv_sup':I(0,maxga,True).record(),'primal_normal_error_L2':eq.record(),'adjoint_normal_error_L2':et.record(),'primal_trial_normal_L2':qn.record(),'adjoint_trial_normal_L2':tn.record(),'trial_density_L1':bsum.record(),'density_product_error':berr.record(),'actual_pairing_error':pairerr.record(),'cauchy_forward':kf.record(),'cauchy_adjoint':ka.record()}
  records.append(rec);print(json.dumps(rec),flush=True)
 result={'status':'EXACT_INTEGER_OUTPUT_REQUIRES_PROOF_REVIEW','bits':P,'cells':CELLS,'jet_order':NJ,'local_regular_cutoff':NL,'global_w_degree':len(wc)-1,'w_norm':wnorm.record(),'actual_pairing':pair.record(),'density_L1_sum':B.record(),'cost_lower':(I(pair.l,pair.l,True)/I(B.h,B.h,True)).record(),'regular_tail_value':tailv.record(),'regular_tail_derivative':taild.record(),'records':records,'elapsed':time.time()-start}
 result['budget_bounds']=[{'H':str(H),'lower':((I(pair.l,pair.l,True)-dec(H)*I(B.h,B.h,True))/wnorm).record()} for H in ['0.05','0.1','0.25','0.5','1']]
 (O/'ADJOINT_CERTIFICATE.json').write_text(json.dumps(result,indent=2))
 print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2),flush=True)
if __name__=='__main__':run()

```


# Packet component: ADJOINT_CERTIFICATE.json

SHA256: b32471096d4e8005852e5a0eccb2021aa484488ba169f458241cde552ff1d0e1


```json
{
  "status": "EXACT_INTEGER_OUTPUT_REQUIRES_PROOF_REVIEW",
  "bits": 256,
  "cells": 512,
  "jet_order": 20,
  "local_regular_cutoff": 60,
  "global_w_degree": 24,
  "w_norm": {
    "lo_num": "115792089237316196540199994062290175698737426127889579280033825593417318049793",
    "hi_num": "115792089237316196540199994062290175698737426127889579280033825593417318050511",
    "denominator_power_two": 256,
    "display_lo": 1.0,
    "display_hi": 1.0
  },
  "actual_pairing": {
    "lo_num": "22049505717987824330527308342104797529160509773159887916148349377082724735796514",
    "hi_num": "22049511943665061016029984555048949864970956580192921428428720369773838937187137",
    "denominator_power_two": 256,
    "display_lo": 190.4232479370616,
    "display_hi": 190.4233017030596
  },
  "density_L1_sum": {
    "lo_num": "13244974401775839399871252161607756138191908012727246362827863315612081785404064",
    "hi_num": "16963685454190385191429697726610620936539370554976370246802223718932086502649916",
    "denominator_power_two": 256,
    "display_lo": 114.38583144164735,
    "display_hi": 146.50124689799202
  },
  "cost_lower": {
    "lo_num": "150507290448802582734818226656796085358125948740811469464592639322787405468136",
    "hi_num": "150507290448802582734818226656796085358125948740811469464592639322787405468137",
    "denominator_power_two": 256,
    "display_lo": 1.2998063290864152,
    "display_hi": 1.2998063290864152
  },
  "regular_tail_value": {
    "lo_num": "1440116616864703687163240426603886",
    "hi_num": "1440116616864703687163240426603977",
    "denominator_power_two": 256,
    "display_lo": 1.2437089842235948e-44,
    "display_hi": 1.2437089842235948e-44
  },
  "regular_tail_derivative": {
    "lo_num": "11183369599924542953034859856835137120",
    "hi_num": "11183369599924542953034859856835843792",
    "denominator_power_two": 256,
    "display_lo": 9.658146487886748e-41,
    "display_hi": 9.658146487886748e-41
  },
  "records": [
    {
      "side": "plus",
      "forward_trace_sup": {
        "lo_num": "0",
        "hi_num": "4633145527150752019961864174329807831787438672780802267499174698020294",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 4.00126257127558e-08
      },
      "forward_trace_deriv_sup": {
        "lo_num": "0",
        "hi_num": "5519677772805807977178039305290694728549597609685369796403898189884437731",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 4.766886761575926e-05
      },
      "adjoint_trace_sup": {
        "lo_num": "0",
        "hi_num": "4116547874969138614010802496561865452222712222823046471064741105362356",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.555120131334933e-08
      },
      "adjoint_trace_deriv_sup": {
        "lo_num": "0",
        "hi_num": "4904536273756250338519203426946008838124468492893798645713496611279201540",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 4.235640194473381e-05
      },
      "primal_normal_error_L2": {
        "lo_num": "0",
        "hi_num": "306642080178315031966454609265509920639200960479624667234294545410086883503",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.002648212690504714
      },
      "adjoint_normal_error_L2": {
        "lo_num": "0",
        "hi_num": "272468225619518463743930189326649637921073401625922715311053159395695279608",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.002353081522357664
      },
      "primal_trial_normal_L2": {
        "lo_num": "2330322460114313491934143260357905437181077358461445904455056575448035901886281",
        "hi_num": "2438824632307289623829482184293661536760943067316531084146776948308694024874269",
        "denominator_power_two": 256,
        "display_lo": 20.125057553269563,
        "display_hi": 21.062100600921987
      },
      "adjoint_trial_normal_L2": {
        "lo_num": "847240389633259648693640918685190929941233195235600611612539263162144310538702",
        "hi_num": "897162180904450162001743054886544112212267280660289137005192116483800494958190",
        "denominator_power_two": 256,
        "display_lo": 7.316910811556722,
        "display_hi": 7.748043815546966
      },
      "trial_density_L1": {
        "lo_num": "2289150978504797530584618682027067166730792933030808921221279003109637056085817",
        "hi_num": "4164571804681823034655466857830187206873604555559838295569084681060012010825877",
        "denominator_power_two": 256,
        "display_lo": 19.76949369842681,
        "display_hi": 35.965944065026086
      },
      "density_product_error": {
        "lo_num": "0",
        "hi_num": "8115351005277902606321446198270573972898237223273612005956322476571141981513",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.07008553916533511
      },
      "actual_pairing_error": {
        "lo_num": "0",
        "hi_num": "1440156874068777181734056971403526523969844511897411984214929483743657998",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.2437437510235883e-05
      },
      "cauchy_forward": {
        "lo_num": "1145777265782992666943884295475401509823630000592616624585908329429883725136775723",
        "hi_num": "1156773122926641489554050963820705782928155142933819174143654733532033654103701563",
        "denominator_power_two": 256,
        "display_lo": 9895.125593897172,
        "display_hi": 9990.087669597462
      },
      "cauchy_adjoint": {
        "lo_num": "1019728689295802166349422459328229778369299528493478522953213042442893133753365583",
        "hi_num": "1030724546437711658726980823953104084823530585648961888756731154103454492213540041",
        "denominator_power_two": 256,
        "display_lo": 8806.54884122408,
        "display_hi": 8901.510916909348
      }
    },
    {
      "side": "minus",
      "forward_trace_sup": {
        "lo_num": "0",
        "hi_num": "3661837405410418451961984436521057142833286426304293610321888490332055",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.1624245054474086e-08
      },
      "forward_trace_deriv_sup": {
        "lo_num": "0",
        "hi_num": "4534951386306445544751580207711223983793055239593042284182466619725499491",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.916460456130168e-05
      },
      "adjoint_trace_sup": {
        "lo_num": "0",
        "hi_num": "3546053143158503205125390681737767974885612555761704893131907606345614",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.062431264963928e-08
      },
      "adjoint_trace_deriv_sup": {
        "lo_num": "0",
        "hi_num": "4386743821011152346397130532087109131895876971608098391507122288081757562",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.7884659046271365e-05
      },
      "primal_normal_error_L2": {
        "lo_num": "0",
        "hi_num": "251895616215583295026789621272314847028537451177215706464307795072059769660",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.0021754129999271587
      },
      "adjoint_normal_error_L2": {
        "lo_num": "0",
        "hi_num": "243664461869235031481892991852214662873332328858952506281263824409168606663",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.002104327363589097
      },
      "primal_trial_normal_L2": {
        "lo_num": "2359856620211623331868235071937933100675309265736866979686003312664470119511432",
        "hi_num": "2467767570825059185227588433767550676147045306266167074504752898745850335364631",
        "denominator_power_two": 256,
        "display_lo": 20.380119538003076,
        "display_hi": 21.31205669644118
      },
      "adjoint_trial_normal_L2": {
        "lo_num": "1283101952194126526061574613020219800199331732011012132519041628547655658646889",
        "hi_num": "1318569378144063326148181462827495988215828471110607750198786317219031535975436",
        "denominator_power_two": 256,
        "display_lo": 11.08108473251921,
        "display_hi": 11.387387401238195
      },
      "trial_density_L1": {
        "lo_num": "10955823423271041869286633479580688971461115079696437441606584312502444729318247",
        "hi_num": "12782936344639660851845628737768545454640654908815253750106037477621836615030638",
        "denominator_power_two": 256,
        "display_lo": 94.61633774322054,
        "display_hi": 110.39559290135097
      },
      "density_product_error": {
        "lo_num": "0",
        "hi_num": "8061953863623402322280684813617701052212853378004589121145237773666734811888",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 0.06962439244964659
      },
      "actual_pairing_error": {
        "lo_num": "0",
        "hi_num": "1672681744273974156372415104764378699433671240603805276115333999141960617",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.4445561482579423e-05
      },
      "cauchy_forward": {
        "lo_num": "1994736012454015092822017989207558505007033089145696513398300627630641584970636045301",
        "hi_num": "1994747008312322623374189785116616732216937836519282781563330690890629210932867926928",
        "denominator_power_two": 256,
        "display_lo": 17226876.426469844,
        "display_hi": 17226971.388555598
      },
      "cauchy_adjoint": {
        "lo_num": "83964853014500380987775328536926086304343960697448326687825184294930246410230133872",
        "hi_num": "83975848871642217789583553226913803437864203182002034457370331130524968070668686252",
        "denominator_power_two": 256,
        "display_lo": 725134.6233369552,
        "display_hi": 725229.5854126398
      }
    }
  ],
  "elapsed": 1630.0187423229218,
  "budget_bounds": [
    {
      "H": "0.05",
      "lower": {
        "lo_num": "21201321445278304866503077918485855628478899414956285159319172418603148222360608",
        "hi_num": "21201321445278304866503077918485855628478899414956285159319172418603148222492222",
        "denominator_power_two": 256,
        "display_lo": 183.098185592162,
        "display_hi": 183.098185592162
      }
    },
    {
      "H": "0.1",
      "lower": {
        "lo_num": "20353137172568785615110970139596422488123809729558984701552874080114651404599855",
        "hi_num": "20353137172568785615110970139596422488123809729558984701552874080114651404726209",
        "denominator_power_two": 256,
        "display_lo": 175.7731232472624,
        "display_hi": 175.7731232472624
      }
    },
    {
      "H": "0.25",
      "lower": {
        "lo_num": "17808584354440227860934646802928123067058540673367083328253979064649160951317741",
        "hi_num": "17808584354440227860934646802928123067058540673367083328253979064649160951428168",
        "denominator_power_two": 256,
        "display_lo": 153.7979362125636,
        "display_hi": 153.7979362125636
      }
    },
    {
      "H": "0.5",
      "lower": {
        "lo_num": "13567662990892631603974107908480957365283092246380581039422487372206676862514118",
        "hi_num": "13567662990892631603974107908480957365283092246380581039422487372206676862598249",
        "denominator_power_two": 256,
        "display_lo": 117.1726244880656,
        "display_hi": 117.1726244880656
      }
    },
    {
      "H": "1",
      "lower": {
        "lo_num": "5085820263797439090053030119586625961732195392407576461759503987321708684906873",
        "hi_num": "5085820263797439090053030119586625961732195392407576461759503987321708684938410",
        "denominator_power_two": 256,
        "display_lo": 43.92200103906958,
        "display_hi": 43.92200103906958
      }
    }
  ]
}
```


# Packet component: tail_inequalities.py

SHA256: 78918a3d58df1f6680d306f3065f42235973502b091e7d15de31dac6169ce6d8


```python
"""Exact rational hostile checks for every stated tail majorant."""
from fractions import Fraction as F
from pathlib import Path
import math,json
O=Path(__file__).resolve().parent
def odd(n):
 v=1
 for j in range(1,n+1,2):v*=j
 return v
n=61
checks={
 'bernstein_complex_radial_change_lt_one_sixth': 8*F(1,64)*(1+F(2,64))**7<F(1,6),
 'complex_radial_modulus_lt_eight': F(39,5)+F(1,6)<8,
 'imag_cartesian_l1_lt_two': F(1,6)*F(33,32)+F(39,5)*F(3,16)+F(1,6)*F(65,64)+F(39,5)*F(1,64)<2,
 'root_shift_bound': F(129,4096)<F(3,16)**2,
 'root_modulus_bound': 1+F(129,4096)<F(33,32)**2,
 'complex_value_tail_lt_4piW': 2*F(8,7)*F(10**n,odd(2*n-1))<1,
 'complex_radial_tail_lt_4piW': 2*F(8,7)*F(10**n,odd(2*n-1))*(F(n,5)+1)<1,
 'complex_weighted_tail_ratio_lt_one_eighth': F(10,2*n+1)*F((n+2)**2,n*n)<F(1,8),
 'real_weighted_tail_ratio_lt_one_eighth': F(8,2*n+1)*F((n+2)**2,n*n)<F(1,8),
 'radial_tail_factor_suffices': F(8,7)*(F(n,5)+1)<F(2*(n+3),5),
 'composed_tail_factor_suffices': F(8,7)*(8*(F(n,5)+1)+F(n*(n+1),2))<2*(F(8*(n+2),5)+n*(n+1)),
}
# exp(2)<8 by exact Taylor plus geometric remaining-tail bound.
part=sum((F(2**m,math.factorial(m)) for m in range(21)),F(0))
rem=F(2**21,math.factorial(21))/(1-F(2,22))
checks['exp2_lt8']=part+rem<8
# The sequence ratios and polynomial-growth ratios decrease for n>=61;
# all checks at61 thus cover the entire infinite tails.
assert all(checks.values()),checks
data={'method':'EXACT_RATIONAL','first_omitted_degree':61,'checks':checks,'complex_value_tail_fraction_without_8piW':str(F(8,7)*F(10**n,odd(2*n-1))),'complex_radial_tail_fraction_without_8piW':str(F(8,7)*F(10**n,odd(2*n-1))*(F(n,5)+1))}
(O/'TAIL_INEQUALITIES.json').write_text(json.dumps(data,indent=2));print(json.dumps(data,indent=2))

```


# Packet component: TAIL_INEQUALITIES.json

SHA256: e044a8697d64e064bbc10abc6631cceb0611e2482ee2938840cdc45facabdaea


```json
{
  "method": "EXACT_RATIONAL",
  "first_omitted_degree": 61,
  "checks": {
    "bernstein_complex_radial_change_lt_one_sixth": true,
    "complex_radial_modulus_lt_eight": true,
    "imag_cartesian_l1_lt_two": true,
    "root_shift_bound": true,
    "root_modulus_bound": true,
    "complex_value_tail_lt_4piW": true,
    "complex_radial_tail_lt_4piW": true,
    "complex_weighted_tail_ratio_lt_one_eighth": true,
    "real_weighted_tail_ratio_lt_one_eighth": true,
    "radial_tail_factor_suffices": true,
    "composed_tail_factor_suffices": true,
    "exp2_lt8": true
  },
  "complex_value_tail_fraction_without_8piW": "13107200000000000000000000000000000000000000000000000/96765959571792913557231171017935234784818300021749615323536030838859359240727345085230262623",
  "complex_radial_tail_fraction_without_8piW": "5242880000000000000000000000000000000000000000000000/2932301805205845865370641545998037417721766667325745918895031237541192704264465002582735231"
}
```


# Packet component: decimal_binding_check.py

SHA256: efae16f07ad86df5d0c5f3d012830e111a72641bf447d9cbb7dd64601f1404db


```python
"""Checks parsing never changes any carrying decimal-rational input."""
from pathlib import Path
from fractions import Fraction
import json,hashlib
O=Path(__file__).resolve().parent
p=O/'ADJOINT_PROBE.json';raw=p.read_bytes()
ordinary=json.loads(raw)
exact=json.loads(raw,parse_float=Fraction)
count=0
def walk(a,b,path):
 global count
 if isinstance(b,Fraction):
  assert Fraction(str(a))==b,(path,str(a),str(b));count+=1
 elif isinstance(b,dict):
  for k in b:walk(a[k],b[k],path+'/'+k)
 elif isinstance(b,list):
  for i,v in enumerate(b):walk(a[i],v,path+'/'+str(i))
walk(ordinary,exact,'')
o={'status':'EXACT_RATIONAL_BINDING_PASS','decimal_count':count,'input_sha256':hashlib.sha256(raw).hexdigest(),'interpretation':'Every JSON decimal token equals Fraction(str(value)) used by executed certificate, checked against parse_float=Fraction.'}
(O/'DECIMAL_BINDING.json').write_text(json.dumps(o,indent=2));print(json.dumps(o,indent=2))

```


# Packet component: DECIMAL_BINDING.json

SHA256: da9c3a11f92acd648e25253acc8a65bd2693e269ab55cca1fcffb3a1ddde89e2


```json
{
  "status": "EXACT_RATIONAL_BINDING_PASS",
  "decimal_count": 696,
  "input_sha256": "c642c3c06ac59f96d59256ec0455e2b6544fb745b6239194f604a8b9b3184043",
  "interpretation": "Every JSON decimal token equals Fraction(str(value)) used by executed certificate, checked against parse_float=Fraction."
}
```


# Packet component: freeze_bounds.py

SHA256: 3811a672acdc7d63d9923586931646d91e37aab48699a93d9ce2c3a0c4c86224


```python
"""Freeze final carrying rational constants from completed exact integer output."""
import json,math,hashlib
from fractions import Fraction as F
from pathlib import Path
O=Path(__file__).resolve().parent
c=json.loads((O/'ADJOINT_CERTIFICATE.json').read_text())
S=1<<c['bits']
lo=lambda r:F(int(r['lo_num']),1<<r['denominator_power_two'])
hi=lambda r:F(int(r['hi_num']),1<<r['denominator_power_two'])
A=lo(c['actual_pairing']);N=hi(c['w_norm'])
B=sum((hi(r['trial_density_L1'])+hi(r['density_product_error']) for r in c['records']),F(0))
B_lo=max(F(0),sum((lo(r['trial_density_L1'])-hi(r['density_product_error']) for r in c['records']),F(0)))
assert B==hi(c['density_L1_sum'])
assert A>190 and 0<N<F(1001,1000),(A,N)
B_round=10*(B.numerator//(10*B.denominator)+1)
assert 0<B_round<=300,B_round
out={'status':'EXACT_RATIONAL_CONSTANTS_FROZEN_PENDING_INDEPENDENT_ACCEPTANCE','actual_pairing_lower':str(A),'actual_w_norm_upper':str(N),'actual_density_L1_lower':str(B_lo),'actual_density_L1_upper':str(B),'simple_constants':{'A':190,'B':B_round,'N':'1001/1000'},'normal_budget_exact_cancellation_strict_lower':str(F(190,B_round)),'budget_lower_expressions':[{'H':str(H),'strict_lower':str((190-B_round*H)*F(1000,1001)),'display':float((190-B_round*H)*F(1000,1001))} for H in [F(1,20),F(1,10),F(1,4),F(1,2),F(1)] if 190-B_round*H>0],'binding':{p:hashlib.sha256((O/p).read_bytes()).hexdigest() for p in ['ADJOINT_PROBE.json','ADJOINT_CERTIFICATE.json','adjoint_certificate.py','interval_primitives.py','TAIL_INEQUALITIES.json','DECIMAL_BINDING.json']},'semantics':'Only designated one-sided upper/lower endpoints carry. The normal-budget lower expressions are lower bounds, not two-sided residual enclosures.'}
(O/'FINAL_BOUNDS.json').write_text(json.dumps(out,indent=2))
statement=f'''# C089 A3 exact selected statement

Scope: one actual nonspherical physical pair; all real smooth complete-wall linear controls. AUTHOR_RESEARCH pending independent acceptance. This is not either alternative of the original unrestricted problem.

Fix the ORIGINAL k>0,d and coefficient-one p=exp(ik x.d). Choose Oe3=d and y=k O^T x. Let D+ and D- be the two radial solids with normalized centers ±2e3 and degree8 Bernstein radii given EXACTLY in PROOF.md §1 and ADJOINT_PROBE.json. They are bounded smooth distinct obstacles with connected exteriors; their complete walls and both physical solutions are retained.

Use s(rtheta)=exp(ikr)f(theta)/(4pi r)+O(r^-2), R=f+−f-, and q_j=partial_nu(p+s_j) on each entire physical wall. For EVERY pair of real C-infinity normal velocities h+,h- on these complete walls, without zonal, bandwidth, Bernstein or finite-parameter restrictions, let J h=F+(−h+q+)−F-(−h-q-), using each full exterior Dirichlet-to-far-field map. Set H=max_j||h_j||_infinity in physical length units.

Then, whenever 190/k−{B_round}H≥0,

    ||R+Jh||_L2(S2) > (1000/1001)(190/k−{B_round}H).

In particular exact complete-data linear cancellation Jh=−R requires

    H > {F(190,B_round)}/k.

At H≤1/(2k), the full L2 residual is strictly larger than {F(1000,1001)*(190-F(B_round,2))}/k.

The proof uses the explicit nonzero global degree24 observation polynomial w whose exact rational coefficients are in ADJOINT_PROBE.json. It establishes Re<R,w>>190/k, ||w||_2<1001/1000, and the sum of the L1 norms of the COMPLETE real physical adjoint wall densities <{B_round}. No finite input-control matrix or sampled boundary residual is a premise.

This statement neither prohibits smaller inexact corrections nor supplies a nonlinear remainder bound, an iteration, a same-data pair or original-class uniqueness. It does not assert that the full normal budget is feasible inside the finite discovery box. It concerns the actual Euler derivative at this fixed non-diagonal pair. Approximate, higher-order, non-Lipschitz and isolated-root possibilities remain open.
'''
(O/'STATEMENT.md').write_text(statement,encoding='utf-8')
print(json.dumps(out,indent=2))

```


# Packet component: FINAL_BOUNDS.json

SHA256: b856d98124d9142f0bbbbefbd07506c753a8aadde234124bed9af9fe94df0d98


```json
{
  "status": "EXACT_RATIONAL_CONSTANTS_FROZEN_PENDING_INDEPENDENT_ACCEPTANCE",
  "actual_pairing_lower": "11024752858993912165263654171052398764580254886579943958074174688541362367898257/57896044618658097711785492504343953926634992332820282019728792003956564819968",
  "actual_w_norm_upper": "115792089237316196540199994062290175698737426127889579280033825593417318050511/115792089237316195423570985008687907853269984665640564039457584007913129639936",
  "actual_density_L1_lower": "13228797096906938094942650030595867863166796922125968161700761755361843908610663/115792089237316195423570985008687907853269984665640564039457584007913129639936",
  "actual_density_L1_upper": "4240921363547596297857424431652655234134842638744092561700555929733021625662479/28948022309329048855892746252171976963317496166410141009864396001978282409984",
  "simple_constants": {
    "A": 190,
    "B": 150,
    "N": "1001/1000"
  },
  "normal_budget_exact_cancellation_strict_lower": "19/15",
  "budget_lower_expressions": [
    {
      "H": "1/20",
      "strict_lower": "182500/1001",
      "display": 182.3176823176823
    },
    {
      "H": "1/10",
      "strict_lower": "25000/143",
      "display": 174.82517482517483
    },
    {
      "H": "1/4",
      "strict_lower": "152500/1001",
      "display": 152.34765234765234
    },
    {
      "H": "1/2",
      "strict_lower": "115000/1001",
      "display": 114.88511488511489
    },
    {
      "H": "1",
      "strict_lower": "40000/1001",
      "display": 39.96003996003996
    }
  ],
  "binding": {
    "ADJOINT_PROBE.json": "c642c3c06ac59f96d59256ec0455e2b6544fb745b6239194f604a8b9b3184043",
    "ADJOINT_CERTIFICATE.json": "b32471096d4e8005852e5a0eccb2021aa484488ba169f458241cde552ff1d0e1",
    "adjoint_certificate.py": "219d5ee9cb7c367458629ff4245f2da989fbfcc664444ec179597271c0f64f0e",
    "interval_primitives.py": "fb7ae5cf8060a7905384a11033dc1892f0736a8e23f1507a75a5be0880a80c4f",
    "TAIL_INEQUALITIES.json": "e044a8697d64e064bbc10abc6631cceb0611e2482ee2938840cdc45facabdaea",
    "DECIMAL_BINDING.json": "da9c3a11f92acd648e25253acc8a65bd2693e269ab55cca1fcffb3a1ddde89e2"
  },
  "semantics": "Only designated one-sided upper/lower endpoints carry. The normal-budget lower expressions are lower bounds, not two-sided residual enclosures."
}
```



# MODULE D — COMPLETE CARRYING TEXT

# A complete-wall limitation of a uniform amplitude-only quadratic remainder

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_WITH_EXACT_DEPENDENCIES. AUTHOR_RESEARCH, awaiting independent review. This is a control-norm obstruction for the SAME original unit plane, not obstacle uniqueness, not failure of real descent, and not a counterpair. The old DtN principal symbol and normal second derivative are reused tools. The precise consequence for a uniform L-infinity-only remainder is the scoped present statement; no priority claim is made.

## Definitions and exact dependency boundary

Fix the original k>0, d, and p=exp(ikx·d), coefficient one. Let D be any nonempty bounded smooth sound-soft obstacle with connected exterior, and Gamma its whole boundary. Use nu pointing out of material. Write q=partial_nu U for its actual physical total field, Lambda for the COMPLETE outgoing exterior Dirichlet-to-Neumann map, and F for its complete f=4pi FF1 boundary-to-far-field map. For real smooth h on Gamma, let D_h have wall x+h(x)nu(x), with the base normal fixed. The parameter h is sufficiently small in a fixed C^m norm, m≥2, so that this is an admissible embedded graph obtained by an ambient diffeomorphism. Put S(h)=f_(D_h) in L²(S²).

The direct-scattering facts (existence, smoothness, Rellich, continuation, C² dependence on each fixed smooth graph direction) and their proofs are in A1/PROOF.md §§2–3 and the read-complete C087 Appendix A. No uniform quantitative inverse follows from those existence facts.

The precise reused local symbol proof was read in full in phase061/continuation_003/adjoint_support/HOSTILE_SECOND_JET_CHECK.md §4 and phase062/continuation_002/SUBMITTED_PROOF_REQ2b.md §§1–3 (the complete dependency at lines784–848). The latter proves the principal symbol for the whole outgoing DtN by a layer PARAMETRIX, without a nonresonance assumption. Its proof is reproduced in the lemma below.

Primary context checked: Girouard–Karpukhin–Levitin–Polterovich, *The Dirichlet-to-Neumann map, the boundary Laplacian, and Hörmander's rediscovered manuscript*, Journal of Spectral Theory12(2022),195–225, DOI10.4171/JST/399, paper_id=GKLP2022-JST399, arXiv:2102.06594v3. The locally stored full primary text was read in §2.1 and §4.1. The precise contextual statement is: on the smooth boundary M of a bounded smooth Riemannian domain, for a real Helmholtz spectral parameter outside the interior Dirichlet spectrum, the interior outward DtN is a classical elliptic operator of order1 with principal symbol |xi|_M; §2.1 writes the Laplace map as sqrt(Delta_M) plus an order0 operator. theorem_id=unnumbered §4.1 symbol statement, with §2.1 formula. This interior theorem is NOT applied to the outgoing exterior. The exterior sign, arbitrary real k and absence of an interior nonresonance restriction are derived next. The primary source supplies no inverse-obstacle or control-attainability conclusion.

# Lemma 1: the whole outgoing DtN has principal symbol minus the metric norm

## statement

For the preceding fixed smooth D and any real k>0, Lambda is locally a classical pseudodifferential operator of order1 on Gamma with principal symbol −|xi|_Gamma. Contributions between disjoint wall charts and different components are smoothing.

## proof

Let Phi_k=e^(ik|x−y|)/(4pi|x−y|), S the single-layer trace, and K the principal-value double-layer trace with material-outward normal. Exterior Green representation and its exterior trace give

    w=D b−S Lambda b,  S Lambda=−I/2+K.                 (1)

In local geodesic surface coordinates, S has leading kernel1/(4pi|x−y|), whose two-dimensional Fourier transform is1/(2|xi|_Gamma). Smooth Taylor expansion of the surface and exp(ikr) gives successive homogeneous symbol terms of lower orders. The kernel of K has numerator nu_y·(x−y)=O(|x−y|²), so K is order−1. Off-diagonal chart and component kernels are smooth.

Construct a local elliptic parametrix P of S: begin with principal symbol2|xi|_Gamma, and recursively choose each lower symbol coefficient to cancel the next term in PS−I. At each degree the nonzero leading symbol of S determines that coefficient. Smooth cutoff summation of the homogeneous corrections gives PS=I+R with R smoothing. This construction is local at large |xi| and never inverts S as a global boundary operator; interior Dirichlet eigenvalues therefore cause no exception. The whole exterior Lambda maps each H^s to H^(s−1) by the combined-layer direct problem and smooth boundary regularity. Consequently R Lambda is smoothing. Applying P to (1),

    Lambda=P(−I/2+K)−R Lambda,

has order1 and principal symbol−|xi|_Gamma. This keeps every remote-wall and radiation contribution in lower or smooth terms. It is not a flat-halfspace replacement for the physical response. QED.

# Lemma 2: a compactly supported real oscillation has a linear-size second far-field response

## statement

There are a smooth coordinate chart, a real compactly supported nonzero bump chi in it, and real smooth controls h_n=chi cos(n s1), n=1,2,..., such that

    (1/n) D²S(0)[h_n,h_n] -> F(−lambda chi² q)
       in L²(S²),                                       (2)

where lambda=|d s1|_Gamma>0 on the support. The limit is nonzero. In particular the second response norms grow linearly in n while ||h_n||_infty is uniformly bounded.

## proof

The actual q cannot vanish on an open wall patch: together with U=0 this would give zero Cauchy data; zero extension and analytic continuation imply U=0 on the connected exterior, contradicting U=p+outgoing and the unit plane at infinity. Choose a patch on which q is nonzero and a nonzero chi compactly supported there. Shrink to a coordinate rectangle with coordinate s1 and lambda>0.

For the fixed normal graph path t h_n, differentiating the whole zero trace twice gives outgoing Euler fields

    v_n|Gamma=−h_n q,
    z_n|Gamma=2h_n Lambda(h_n q)+H h_n²q,  H=div_Gamma nu. (3)

Only the outgoing scattered part is differentiated; the Euler derivative of the prescribed incident plane is zero. Both derivatives are actual direct-problem derivatives, and Lambda in(3) is the whole physical exterior map.

The principal symbol in Lemma1 implies the concrete oscillatory estimate

    Lambda(chi q exp(±in s1))
      =−n lambda chi q exp(±in s1)+r_n^±,
    ||r_n^±||_L²(Gamma)≤C,                               (4)

where C is finite and independent of n for this one fixed amplitude and chart. To verify the estimate directly in the local symbol integral, conjugate by exp(±in s1), shifting xi to xi±n e1. In |xi|≤n/2 the order1 principal symbol differs from −n lambda by O(1+|xi|); the amplitude's Fourier transform is Schwartz, so its integral is uniformly bounded. In |xi|>n/2, the symbol is O(n+|xi|), and any prescribed inverse power of n is gained from that Schwartz tail. Order0 and lower symbols contribute a uniformly bounded term by the same split. The off-chart smoothing kernel applied to the supported oscillation is O(n^-N) for every N, by integration by parts in s1. This proves (4) globally in L², not merely a formal point symbol.

Taking the half-sum in(4) and substituting in(3),

    z_n|Gamma /n =−lambda chi²q
       −lambda chi²q cos(2n s1)+O_L²(1/n).               (5)

The curvature term contributes O_L²(1/n), because h_n is uniformly bounded. The error 2h_n r_n/n has the same bound. The far-field map F has a smooth kernel in the boundary point and observation angle: this follows either from the combined-layer solution or from the exact reciprocal representation f_b(theta)=integral b q^(-theta). Thus applying F to the supported cos(2n s1) term gives convergence to zero in each angular C^r norm by repeated integration by parts. Applying F to the L² error gives convergence to zero in L². Since D²S(0)[h_n,h_n]=F(z_n|Gamma), equation(2) follows.

The boundary datum −lambda chi²q is nonzero. If its outgoing far field were zero, Rellich plus connected-exterior continuation would make its outgoing solution identically zero, contradicting its nonzero whole boundary trace. Thus the limit in(2) is nonzero. QED.

# Theorem: no uniform amplitude-only quadratic remainder on the complete real smooth wall-control space

## statement

For every nonempty admissible smooth D at the original fixed k,d and coefficient-one plane, and every fixed integer m≥2, there do not exist K<infinity and epsilon>0 such that

    ||S(h)−S(0)−DS(0)h||_L²(S²) ≤ K ||h||_infty²       (6)

for every real smooth h with ||h||_C^m<epsilon and an admissible normal-graph obstacle D_h. The failure already occurs in arbitrarily small controls supported in one fixed wall patch. Holding the other member of any distinct admissible pair fixed gives the same failure for the full residual R=f1−f2, while preserving distinctness for sufficiently small graph amplitudes.

More generally (6) cannot hold with the spectral surface H^s norm squared in place of ||h||_infty² for any 0≤s<1/2, even when its quantification is restricted to a fixed C^m neighborhood. This theorem makes no assertion at s≥1/2, gives no lower bound for the residual itself, and does not rule out uniform remainders in a stronger control norm or on a fixed finite-dimensional family.

## proof

Assume(6). Use the controls h_n from Lemma2. For each FIXED n, the real graphs t h_n are admissible and lie in the asserted C^m neighborhood for all sufficiently small |t|. Smooth direct dependence gives, in L²,

    S(t h_n)=S(0)+t DS(0)h_n+(t²/2)D²S(0)[h_n,h_n]+o(t²).

Apply(6), divide by t² and let t->0 for this fixed n. It follows that

    (1/2)||D²S(0)[h_n,h_n]||≤K||h_n||_infty²
      ≤K||chi||_infty².                                (7)

Lemma2 makes the left side grow linearly with n, a contradiction. The order of limits is first t->0 for each n, then n->infinity; no uniform shape radius in n is assumed. Hence a fixed C^m safety neighborhood does not rescue(6). All deformations used in this argument are individually finite smooth physical obstacles, and no oscillatory limiting obstacle is asserted.

For H^s, fixed-chart Fourier shifting gives ||chi cos(n s1)||_H^s≤C_s n^s. The same inequality then bounds the second response by2K C_s² n^(2s), contradicting its linear growth whenever2s<1. Finally the pair residual with the second obstacle fixed has identical first and second derivatives (up to the harmless subtraction of its constant far field). If the initial pair is distinct, compactness of their closures and their positive Hausdorff distance ensure sufficiently small normal graphs retain distinctness. QED.

## Scope and first remaining arrow

This result explains why the all-control linear L-infinity budget witness cannot receive a quadratic nonlinear correction with the SAME norm by assertion alone. It does not obstruct the selected degree8 Bernstein step, whose norms are equivalent in its finite-dimensional parameter space. It also does not prove that the stronger-norm remainder needed by the attachment is impossible; obtaining a useful quantified one there remains the first open arrow. The theorem reuses old principal-symbol machinery and does not repeat the old projected-normal stationary-Hessian conclusion as if it were new.

## Reproducibility and hostile checks

This analytic result does not depend on `HIGH_FREQUENCY_TEST.json`. That file is a diagnostic on the exact current nonspherical candidate; degree48 is rejected for inaccurate second-source holdout. The analytic proof handles q zeros by choosing one nonzero patch, keeps all background feedback through Lambda, retains the curvature term before estimating it, and uses the full far field after smoothing instead of a finite-mode equality. At zero h the remainder is zero; at a diagonal pair moving only one side still gives the same local norm obstruction, while a common gauge motion is a different direction. No unconstrained complex wall load is supplied as a shape direction: every h_n is explicitly real.



# MODULE E — COMPLETE CARRYING TEXT

# Complete angular-energy obstruction at the finite decreasing departure

Status: AUTHOR_RESEARCH pending independent audit and fresh submission.
Original problem UNRESOLVED. The radial Poincare and positive-weight
identities are classical methods, not priority claims. The new carrying
input proposed here is their exact application to the complete current
physical pair after a finite real correction beyond the old width test.

## Exact pair and statement

Use normalized y=k O^T x with Oe3=d; k,d and the coefficient-one incident
plane remain fixed in physical coordinates. Set c_plus=2e3,c_minus=-2e3.
For mu=omega3 let r_j(mu)=6+sum_(l=0)^8 beta_jl B_l^8((mu+1)/2).
The obstacles are the complete radial solids about their own centers.
The following strings are exact rational numbers:

    beta_plus=[-0.10847225390155567,1.8,1.0625338804389408,
               -0.2,-0.2,-0.2,-0.2,-0.2,1.0000000000000004]
    beta_minus=[-0.2,0.6459301464936247,-0.2,-0.2,-0.2,
                -0.2,-0.2,1.8,1.8].

Let Omega=D_plus minus closure(D_minus). For every complex v in H01(Omega),

    integral_Omega |grad v|² > (1001/1000) integral_Omega |v|²

when v is nonzero. In particular the COMPLETE Dirichlet spectrum is above
frequency one. The two actual original-unit-plane far fields cannot agree.
In physical coordinates the spectral bound is (1001/1000)k².

Both directed origin-ray widths exceed pi: the positive axial difference is
8000000000000001/2500000000000000 and the negative axial difference is
390847225390155567/10^17. Thus the old maximum-width<=pi test does not
establish this exclusion. The new angular term does. This does not rule out
the whole broad beta box, arbitrary further controls, or original obstacles
outside this specified geometry. A decreasing nonzero far-field residual
is completely consistent with this exclusion.

## 1. Whole geometry and true origin rays

All coefficients lie in[-1/5,9/5]. Bernstein positivity gives
29/5<=r<=39/5 and |r'(mu)|<=8. The radial surfaces are analytic embedded
spheres. Each contains B_(19/5)(0) and is contained in B_(49/5)(0).
For its center c e3, c=plus/minus2, a nonunit outward normal is

    n=omega-(r'/r)(e3-mu omega).

At x=c e3+r omega,

    x dot n=r+c mu-c r'(1-mu²)/r >=r-2-16/r>=151/145>0.

Every origin ray starts inside and ends outside; each wall crossing is
strictly outward. A second crossing would require an intervening inward
crossing, so each origin ray meets the wall exactly once. Let rho_j(eta)
be that unique radius, with eta now the ORIGIN direction's e3 coordinate.
The bodies and their union are origin-radial. Their individual and common
exteriors have radial access to infinity and are connected. The notation
eta and local mu is distinguished in the exact root calculation below.

The complete coefficient box preserves fixed exclusive closed balls
P_j=B_(1/4)(plus/minus7.5e3): own-center distance is at most23/4,
while opposite-center distance is at least37/4. Thus own clearance is at
least1/20 and opposite clearance at least29/20. In particular Omega is
nonempty. Smooth one-sided walls and distinctness do not depend on a
zero residual or on any numerical fit.

## 2. Radial and angular energy retained together

Put L(omega)=(rho_plus-rho_minus)_+. Initially take v smooth and compactly
supported in Omega, extend it by zero, and let w(r,omega)=r v(r,omega).
No obstacle field is being continued through a solid: w here is just a
Sobolev test function. Integration by parts along each ray, with both
endpoint values zero, gives

    integral r² |partial_r v|² dr=integral |partial_r w|² dr.

The cross term from partial_r(w/r) cancels the |w|²/r² term exactly.
The full three-dimensional energy is therefore

    integral_Omega |grad v|²
     =integral[|partial_r w|²+r^(-2)|grad_S w|²] dr dS.

On each nonempty interval of length L(omega), the one-dimensional
Dirichlet sine-series inequality yields

    integral |partial_r w|² dr >=pi²/L(omega)² integral |w|² dr.

Every point has r< R=49/5, and the angular energy is nonnegative. Hence
we may FIRST replace its coefficient r^(-2) by the constant R^(-2).
This ordering matters because the next angular potential can be negative.

For any positive smooth phi on the whole sphere and any complex smooth a,
integration by parts proves the exact identity

    integral_S |grad_S a|²
     =integral_S phi² |grad_S(a/phi)|²
       +integral_S (-Delta_S phi/phi)|a|².

Apply this at each r to the zero extension of w, and choose
phi(omega)=exp(2 eta), eta=omega3. Direct differentiation gives

    -Delta_S phi/phi=4 eta²+4 eta-4.

Combining the preceding NONNEGATIVE-energy comparison and this identity,

    integral_Omega |grad v|²
     >=integral_Omega [pi²/L(eta)²
             +(4 eta²+4 eta-4)/(49/5)²] |v|².

Values where L=0 do not contain Omega and impose no condition. Smooth
compactly supported approximation extends the eventual uniform lower
bound to every v in H01(Omega), including rough intersection seams.
No finite spherical modes or eigenvalue approximations enter this argument.

## 3. Complete exact inequality for this geometry

The producer `escape_angular_certificate.py` encloses origin-ray roots by
integer intervals with common denominator2^100. For s>0 and origin cosine
eta, set

    q=sqrt(s²+4-2c s eta), local_mu=(s eta-c)/q,
    F(s,eta)=q-r(local_mu), c=plus/minus2.

By section1 the unique true root is rho_j(eta). F<0 is the actual inside
side and F>0 the outside side. The exact code encloses q by integer square
root and r by all eight de Casteljau stages. It also intersects q with the
proved geometric bounds s-2<=q<=s+2 and r with[29/5,39/5]. These are valid
REAL geometry bounds, not assumptions about complex continuation.

On an angular cell I, the lower radial bracket is retained only when the
ENTIRE interval evaluation F(s,I) is strictly negative; the upper bracket
is retained only when the ENTIRE evaluation is strictly positive. The
initial brackets3 and10 are justified analytically by distance bounds5<29/5
and8>39/5, and are checked by the clipped intervals. The two35-step searches
need no monotonicity of interval overestimation: every finally retained
endpoint is tested with its required sign. Unique true ray crossing makes
these signs sufficient to enclose every root for every eta in the cell.

Consequently L on I is at most rho_plus.upper-rho_minus.lower. The code
uses the exact minimum of4 eta²+4 eta-4 on I (vertex eta=-1/2 included).
It computes a strict rational LOWER bound for pi from

    pi=16 atan(1/5)-4 atan(1/239),

using16 and15 alternating terms respectively. The first truncated atan
is a lower bound, the second an upper bound. The identity follows by the
tangent addition formula and the angle range0<4atan(1/5)-atan(1/239)<pi/2.

Adaptive dyadic subdivision terminates with13 closed cells whose interiors
are disjoint and whose union is[-1,1]. `ESCAPE_ANGULAR_CERTIFICATE.json`
contains EVERY bracket, cell and rational lower bound. On every cell with
positive width upper bound it checks exactly

    pi_lower² / width_upper²
      + min_I(4 eta²+4 eta-4)/(2401/25) >1001/1000.

No floating point enters these tests. Cells of nonpositive width upper
bound contain no Omega. The actual return reports13 covered cells,
0 unresolved cells and complete=true. The smallest margin is positive;
the producer's exact rational comparisons, not printed decimals, carry it.
The preliminary broad-cell interval failures and their repairs remain
in v0/v1 source and logs; neither failed version produced a theorem claim.

This proves the strict energy bound in the statement. Compactness of H01
in L2 for this bounded open set follows by zero extension to a containing
box and its sine-series tail bound, if a spectral formulation is desired.
The contradiction below needs only the proved energy inequality.

## 4. Return to the unchanged complete physical pair

Assume for contradiction that these two actual original-unit-plane far
fields agree. Their outgoing difference has zero full far field and hence
vanishes outside a sphere by its complete spherical Hankel expansion.
Interior analytic continuation makes U_plus=U_minus on the connected
common exterior, whose radial accessibility was proved in section1.

The ACTUAL U_minus is defined on all of Omega. Its trace is zero on the
whole boundary of Omega: on its own wall by sound softness; on the exposed
plus wall by equality from the common exterior and the plus zero wall;
on intersections by continuity. No opposite field is read in its solid.

Smoothness up to the original minus wall allows U_minus, multiplied by a
large smooth cutoff, to be extended by zero across its OWN solid as a
Lipschitz function. Its whole boundary trace on Omega is zero, so its size
there is bounded by a constant times distance to the complement. Cutting
off an epsilon boundary layer changes the H1 norm by a quantity tending
to zero: the derivative O(epsilon^-1) is canceled by this distance bound,
and the measure of the interior layer tends to zero. Subsequent interior
mollification proves U_minus|Omega belongs to H01(Omega), without assuming
finitely many intersection pieces, a Lipschitz seam or a classical defect
normal. Both actual phases and every old wall are retained.

Testing its genuine Helmholtz equation with its conjugate gives

    integral_Omega |grad U_minus|²=integral_Omega |U_minus|².

The strict energy bound forces U_minus=0 on nonempty Omega. Unique
continuation on its connected true exterior then forces it identically
zero, contradicting U_minus=exp(iy3)+outgoing at infinity. Thus the complete
physical far fields differ. This argument is a STATIC restriction on this
specified pair, not a repairability, continuation-path or arbitrary-class
reduction assumption. All individual scattering problems retain the
nonhomogeneous unit incident sphere data.

## Reproduction, scope and first original gap

Run `escape_angular_certificate.py` with the existing installed interpreter.
It reads only the exact frozen root ESCAPE_CORRECTION geometry and writes
its exact certificate. The finite-wave response is independently bounded
by A2; no response approximation is a premise of the spectral exclusion.

This result demonstrates an actual failure of the proposed inference
"cross both pi-width tests while decreasing the physical residual, hence
the endpoint has escaped thin-defect obstructions." The stronger angular
energy remains an obstruction here. It does NOT prove that passing this
new sufficient test, or increasing the width further, yields matching.
First original open arrow: enough actual full-field correction to a
distinct legal zero endpoint, or an all-original-class impossibility proof.

# Complete standalone exact fixture and producer

Save the following fixture as ESCAPE_CORRECTION.json beside the producer. Only beta_after is read. These exact rational strings coincide with the original raw full-response geometry. The producer historical header says beta2; its actual data and the theorem are the stated width3.2 departure. No other raw solver array is used.

```json
{
  "beta_after": [
    "-0.10847225390155567",
    "1.8",
    "1.0625338804389408",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.0000000000000004",
    "-0.2",
    "0.6459301464936247",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.8",
    "1.8"
  ]
}
```

```python
"""Exact integer outward intervals; certifies origin-ray E+ width at beta2.
Only Python stdlib. No floating point enters any certificate assertion.
"""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json,time
S=1<<100
def rat(x):
 q=Fraction(x);p=q.numerator*S;d=q.denominator;return (p//d,-((-p)//d))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 p=[x*y for x in a for y in b];return min(p)//S,-((-max(p))//S)
def div(a,b):
 assert b[0]>0
 p=[Fraction(x*S,y) for x in a for y in b]
 return min(p).numerator//min(p).denominator,-((-max(p).numerator)//max(p).denominator)
def sqrt(a):
 assert a[0]>=0
 lo=isqrt(a[0]*S);hi=isqrt(a[1]*S)
 if hi*hi<a[1]*S:hi+=1
 return lo,hi
ONE=rat(1);TWO=rat(2);FOUR=rat(4);SIX=rat(6)
ROOT=Path(__file__).resolve().parent
entry=json.loads((ROOT/'ESCAPE_CORRECTION.json').read_text(),parse_float=str)
bp_s=entry['beta_after'][:9]
bm_s=entry['beta_after'][9:]
bp=list(map(rat,bp_s));bm=list(map(rat,bm_s))
def F(s,mu,c,b):
 q2=sub(add(mul(s,s),FOUR),mul(mul(rat(2*c),s),mu))
 # All evaluated s>=3, |c|=2; true distance >=s-2 independently of mu.
 geometric_lower=((s[0]-2*S)**2)//S
 geometric_upper=-(-((s[1]+2*S)**2)//S)
 q=sqrt((max(q2[0],geometric_lower),min(q2[1],geometric_upper)))
 local=div(sub(mul(s,mu),rat(c)),q);t=div(add(local,ONE),TWO)
 # This geometric local cosine is known analytically in [-1,1].
 t=(max(0,t[0]),min(S,t[1]));omt=sub(ONE,t);p=b[:]
 for j in range(8):p=[add(mul(omt,p[k]),mul(t,p[k+1])) for k in range(len(p)-1)]
 radius_interval=add(SIX,p[0])
 # Real local t lies in[0,1]; exact Bernstein positivity gives29/5<=r<=39/5.
 radius_interval=(max(radius_interval[0],rat(Fraction(29,5))[0]),min(radius_interval[1],rat(Fraction(39,5))[1]))
 return sub(q,radius_interval)
def root(mu,c,b):
 lo=3*S;hi=10*S
 assert F((lo,lo),mu,c,b)[1]<0
 assert F((hi,hi),mu,c,b)[0]>0
 for _ in range(38):
  mid=(lo+hi)//2;v=F((mid,mid),mu,c,b)
  if v[1]<0:lo=mid
  elif v[0]>0:hi=mid
  else:raise RuntimeError('Indeterminate interval sign: increase precision, never guess.')
 return lo,hi

def roots_over_cell(mu,c,b):
 # Retain ONLY certified inside lower and outside upper endpoint signs.
 lo=3*S;hi=10*S
 assert F((lo,lo),mu,c,b)[1]<0
 assert F((hi,hi),mu,c,b)[0]>0
 left,right=lo,hi
 for _ in range(35):
  mid=(left+right)//2
  if F((mid,mid),mu,c,b)[1]<0:left=mid
  else:right=mid
 lower=left
 left,right=lo,hi
 for _ in range(35):
  mid=(left+right)//2
  if F((mid,mid),mu,c,b)[0]>0:right=mid
  else:left=mid
 upper=right
 assert F((lower,lower),mu,c,b)[1]<0
 assert F((upper,upper),mu,c,b)[0]>0
 return lower,upper

def atan_sum(z,n):return sum(((-1)**j*z**(2*j+1)/(2*j+1) for j in range(n)),Fraction(0))
pi_lower=16*atan_sum(Fraction(1,5),16)-4*atan_sum(Fraction(1,239),15)
target=Fraction(1001,1000)
R2=Fraction(2401,25)
rows=[];unresolved=[]
stack=[(Fraction(-1),Fraction(1),0)]
start=time.time()
while stack:
 left,right,depth=stack.pop();mu=(rat(left)[0],rat(right)[1])
 rp=roots_over_cell(mu,2,bp);rm=roots_over_cell(mu,-2,bm)
 L=Fraction(rp[1]-rm[0],S)
 vertex=max(left,min(right,Fraction(-1,2)))
 angular=(4*vertex**2+4*vertex-4)/R2
 lower=None if L<=0 else pi_lower**2/L**2+angular
 if lower is None or lower>target:
  rows.append({'left':str(left),'right':str(right),'depth':depth,'rho_plus':[str(Fraction(t,S)) for t in rp],
               'rho_minus':[str(Fraction(t,S)) for t in rm],'width_upper':str(L),'angular_lower':str(angular),
               'spectral_lower':None if lower is None else str(lower)})
 elif depth>=18:
  unresolved.append({'left':str(left),'right':str(right),'depth':depth,'width_upper':str(L),'spectral_lower':str(lower)})
 else:
  mid=(left+right)/2;stack.append((mid,right,depth+1));stack.append((left,mid,depth+1))
 if len(rows)+len(unresolved)>10000:raise RuntimeError('Bounded cell budget exceeded; do not invent completion')
out={'scope':'Exact cell test of pi²/L(mu)²+(4mu²+4mu-4)/(49/5)²>1001/1000; applies only after complete radial-angular energy proof',
     'beta_plus':bp_s,'beta_minus':bm_s,'pi_lower':str(pi_lower),'R_squared':str(R2),'target':str(target),
     'covered_cells':len(rows),'unresolved_cells':len(unresolved),'complete':not unresolved,'rows':rows,'unresolved':unresolved,
     'seconds_noncertificate':time.time()-start}
Path(__file__).with_name('ESCAPE_ANGULAR_CERTIFICATE.json').write_text(json.dumps(out,indent=2))
print(json.dumps({k:v for k,v in out.items() if k not in ['rows','unresolved']},indent=2))

```

# Actual exposed complete exact certificate

```json
{
  "scope": "Exact cell test of pi\u00b2/L(mu)\u00b2+(4mu\u00b2+4mu-4)/(49/5)\u00b2>1001/1000; applies only after complete radial-angular energy proof",
  "beta_plus": [
    "-0.10847225390155567",
    "1.8",
    "1.0625338804389408",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.0000000000000004"
  ],
  "beta_minus": [
    "-0.2",
    "0.6459301464936247",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.8",
    "1.8"
  ],
  "pi_lower": "828181970342875456047538236901018643267241877871089469839021700148006692466227284658561575703702993164/263618508719308187811478793570910891273949373158331643045209127475570588513789703138172626495361328125",
  "R_squared": "2401/25",
  "target": "1001/1000",
  "covered_cells": 13,
  "unresolved_cells": 0,
  "complete": true,
  "rows": [
    {
      "left": "-1",
      "right": "0",
      "depth": 1,
      "rho_plus": [
        "132073805071/34359738368",
        "259045995381/34359738368"
      ],
      "rho_minus": [
        "187063453505/34359738368",
        "168362718005/17179869184"
      ],
      "width_upper": "17995635469/8589934592",
      "angular_lower": "-125/2401",
      "spectral_lower": "49437741446522429657351831051168165498730167734215185690425300052058414257301541125867803122457775551885960977990102995583411904368709759712379973222008839548241078004243899984778794956774650521449705726850323401787429133619/22505370774317373552321259922728173465427958440655074112616084637760290154135238647751688665037470439118180434763799450704038669805630551241632418527835890109139134974971845649546948499308829383380725630559027194976806640625"
    },
    {
      "left": "0",
      "right": "1/4",
      "depth": 3,
      "rho_plus": [
        "96672524045/17179869184",
        "237220851243/34359738368"
      ],
      "rho_minus": [
        "89715455017/17179869184",
        "113197526721/17179869184"
      ],
      "width_upper": "57789941209/34359738368",
      "angular_lower": "-100/2401",
      "spectral_lower": "800084141466018202508640587851445254655769180751267603106350922671231661965567651492903802225929338517151094159858361526104549137287957138934458320998343863120133920150204672518439441717987043133182933481954217321054920825404/232089932983307005982244100758125363015722375751272066502619307417694020374385499523788729379565046998076607221754695555634065792112301410124194596353397449520659802803359343975829844931857426360011231736280024051666259765625"
    },
    {
      "left": "1/4",
      "right": "1/2",
      "depth": 3,
      "rho_plus": [
        "205030563995/34359738368",
        "118885116363/17179869184"
      ],
      "rho_minus": [
        "87760191189/17179869184",
        "239949281255/34359738368"
      ],
      "width_upper": "15562462587/8589934592",
      "angular_lower": "-275/9604",
      "spectral_lower": "28644269948702856804648112372423753529341601120027987949421187398275172458849507435298959097251905926496573688081332888804412834771389600185488770545728394116509995625057371851441035003200408433110399734580895743425998846443/9617681478880388342123201524066748290647730109963193685674238786573157586094439130681807736291799923623782803981063964258370390560329968999488219274875262669492746327075510797754900188527571458507736679166555404663085937500"
    },
    {
      "left": "1/2",
      "right": "3/4",
      "depth": 3,
      "rho_plus": [
        "56138151737/8589934592",
        "255860974703/34359738368"
      ],
      "rho_minus": [
        "21268372711/4294967296",
        "28369381423/4294967296"
      ],
      "width_upper": "85713993015/34359738368",
      "angular_lower": "-25/2401",
      "spectral_lower": "804434305768118508269048971957244222970892615266287695621354443736659955450676362011229352093944910577762557553419206141092041492403903837151067627564755868635877316242280449833341074408500676283613838998213589555399403247279/510569952359514658699355193511568535078434852182558580869539066547042775187701439915169108194044647291181484569435265399137497383113684743773620582775380788350643450530479722580166576130500377672660761163569986820220947265625"
    },
    {
      "left": "3/4",
      "right": "7/8",
      "depth": 4,
      "rho_plus": [
        "15534148629/2147483648",
        "275152527473/34359738368"
      ],
      "rho_minus": [
        "180957136323/34359738368",
        "53145942643/8589934592"
      ],
      "width_upper": "47097695575/17179869184",
      "angular_lower": "125/9604",
      "spectral_lower": "116825138543531801039587831290454821908712167549031905618397230730936328200188714130702945547515766268322642489390175417836414745160804856067286627820604225104901939757372456234521375133820254293003938898921038475260391870147/88087252767536344004033001104190167266977643143581787519048049460343980085966798664610302787129770021536980659132720767251170578642431928360376984816145604729505732302544086030832767159060026074257621075958013534545898437500"
    },
    {
      "left": "7/8",
      "right": "15/16",
      "depth": 5,
      "rho_plus": [
        "272841521237/34359738368",
        "72423483219/8589934592"
      ],
      "rho_minus": [
        "189095211779/34359738368",
        "205803512521/34359738368"
      ],
      "width_upper": "100598721097/34359738368",
      "angular_lower": "1025/38416",
      "spectral_lower": "1893749764809592733492258963233754779632309400786551909276965467385998447978137148233928609263816003011333651660730725782150313686730315162822982794608360773121512553475305113015907044323514365375862513720237128204111338281727/1607528419953680489836084205615264329140715149997148748443630769394018021464055417707447977875066244325431478549351869423840462065377144498533261860002577279993624808995267756663196875854815459661040222272276878356933593750000"
    },
    {
      "left": "15/16",
      "right": "31/32",
      "depth": 6,
      "rho_plus": [
        "144510871903/17179869184",
        "18671439891/2147483648"
      ],
      "rho_minus": [
        "96963446649/17179869184",
        "202512459035/34359738368"
      ],
      "width_upper": "52408072479/17179869184",
      "angular_lower": "5225/153664",
      "spectral_lower": "1910197901453297841149242074108873558335502664858232302693872483354471668314041117789658245773346624871623787325690044186959926718430291333985125836996358000807688378005482645117155928567774405453141486323617808288339853906727/1745139328426486444273798658858724547392233845990240352657317867233481878985449720653047956725030637181606214138306481912805793563864388671664291309381774706821508826313071405765629806605687690534978173673152923583984375000000"
    },
    {
      "left": "31/32",
      "right": "63/64",
      "depth": 7,
      "rho_plus": [
        "37320332649/4294967296",
        "303797635881/34359738368"
      ],
      "rho_minus": [
        "196540194891/34359738368",
        "200891383817/34359738368"
      ],
      "width_upper": "53628720495/17179869184",
      "angular_lower": "23225/614656",
      "spectral_lower": "53757382652171757251333976408571654047164260687611628541792991272031673170707500068163666241685703396100163815520272238344889693226845523696835234028996250616481998877064911364323072925526916524947053205846239172864073770716481/51166608809880423357630336364011116931076974668988419742107146419918270946742180156383427243544268241697313639496400075506967905119298439567921580217937486489200958111610643966577077756952007803192827850580215454101562500000000"
    },
    {
      "left": "63/64",
      "right": "127/128",
      "depth": 8,
      "rho_plus": [
        "303751008769/34359738368",
        "306468008131/34359738368"
      ],
      "rho_minus": [
        "49474171547/8589934592",
        "200086917511/34359738368"
      ],
      "width_upper": "108571321943/34359738368",
      "angular_lower": "97625/2458624",
      "spectral_lower": "862492722889118161220747625799755288608411648350186392793495823168267584585853953195841267545828775430170499577658614036615445562397542460632106497981687248986563900450411622951770436942972082376811135437666636899282364169354321/838845551882523526628642254432721957951727153497749706624203997014121722279408553599991342756748724744199690397473601656724333835092067130808558836986018621856399274817858510104323621625610485352808609604835510253906250000000000"
    },
    {
      "left": "127/128",
      "right": "255/256",
      "depth": 9,
      "rho_plus": [
        "306456161625/34359738368",
        "307840240573/34359738368"
      ],
      "rho_minus": [
        "49646854995/8589934592",
        "49921549219/8589934592"
      ],
      "width_upper": "109252820593/34359738368",
      "angular_lower": "400025/9834496",
      "spectral_lower": "493562778351381448314315906497317182331473616746555750440429174704048852224504139305539043476800808213200037753487507875833526956749952637184406387703202063917662019084085753970836063259996168026592665109321721434689605871606487/485376808603308680290401244909632374304660898532047145411463692750562349527728139653699977516932106609472663725861999745452630788538343988041106279130284709788555689773019491022659277490447493619285523891448974609375000000000000"
    },
    {
      "left": "255/256",
      "right": "511/512",
      "depth": 10,
      "rho_plus": [
        "307837255381/34359738368",
        "154267887213/17179869184"
      ],
      "rho_minus": [
        "198935910171/34359738368",
        "1558486047/268435456"
      ],
      "width_upper": "109599864255/34359738368",
      "angular_lower": "1619225/39337984",
      "spectral_lower": "1975703534761576493141276127170227393278104942204877242071504063355239655565904740792685805657053620443155428374128251130765453917937891508240530432096511756827233549600670055663601924519168850426680344277892316043762543359472823/1953861294045112700555370473637786024618557676510881166193767147073315451917250452609179614569240719829834205883222025365946839829390968294516337632142353314562468266440895374011992302598628157284110784530639648437500000000000000"
    },
    {
      "left": "511/512",
      "right": "1023/1024",
      "depth": 11,
      "rho_plus": [
        "77133756297/8589934592",
        "154442957507/17179869184"
      ],
      "rho_minus": [
        "199110936085/34359738368",
        "199386316869/34359738368"
      ],
      "width_upper": "109774978929/34359738368",
      "angular_lower": "6515225/157351936",
      "spectral_lower": "7905752591624926268141421135511889333830524799284563315787125244833306837306802008359587652282405578788141885114247635380619759922213600162201185415673947102829646447241466189261632279368003959570528113461512358130566988623438167/7840439595515620338320468297512751338168416540486105518350924747074275001290137115580465508300456316154750407459904921787488092514717360478088223639328019982439422017403982936434464079411554848775267601013183593750000000000000000"
    },
    {
      "left": "1023/1024",
      "right": "1",
      "depth": 11,
      "rho_plus": [
        "154442832263/17179869184",
        "77309411329/8589934592"
      ],
      "rho_minus": [
        "99553553385/17179869184",
        "99668195927/17179869184"
      ],
      "width_upper": "55065269273/17179869184",
      "angular_lower": "26137625/629407744",
      "spectral_lower": "1129831562690728768318627684082136657279580017297427579294479031806866198203927009094637793502718473904278032649900823810137876192672059837268771970216644116374381378121969585872846409861197821563227296000804650094048283531026881/1127330285365243398909687849258191261891792529782469439571125333685476361057543355677702935419338780026987676548013967825657123451193080000479557249141116150483787505412031444208884067847975529730319976806640625000000000000000000"
    }
  ],
  "unresolved": [],
  "seconds_noncertificate": 0.3232431411743164
}
```



# Conclusion and exact limitation

The complete arguments in Modules A–E prove precisely Parts A–E of the separately frozen submitted statement. They establish actual non-diagonal finite complete-residual decrease, the actual selected two-sided J and C and finite nonlinear error, an all-real-control linear cost at the stated base, failure of a uniform weak-control-norm quadratic remainder, and the stated specific-pair angular-energy exclusion. They supply neither uniform continued correction to zero nor an original all-class theorem or legal equal-data pair. Original status remains UNRESOLVED.
