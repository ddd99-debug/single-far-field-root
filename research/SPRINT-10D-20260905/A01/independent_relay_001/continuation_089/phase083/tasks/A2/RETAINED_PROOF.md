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
