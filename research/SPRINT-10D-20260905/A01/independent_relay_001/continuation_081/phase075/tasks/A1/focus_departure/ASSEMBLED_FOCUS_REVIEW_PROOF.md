# Standalone carrying proof for the bounded focus departure

The original target remains unresolved. Every new numerical carrying statement is scoped below. The frozen first packet is preserved; its missing analytic majorant foundation is explicitly supplied.


# EXACT SCOPED STATEMENT

# Exact scoped statement: two finite departures beyond both width tests

RH_MODE=RETHLAS_ONLY. This is a scoped physical calculation and theorem, not the original all-obstacle uniqueness/counterpair alternative.

Set k=1,d=e3 and use the same coefficient-one incident plane wave p(x)=exp(ix3). Put c±=±2e3 and B_j(mu)=binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j). Every written decimal below is an exact rational.

beta3+=[−.08714675663511271,1.2810722682230195,−.2,−.2,−.2,−.2,−.2,−.2,−.2];

beta3−=[−.2,.6055706029476737,−.2,−.2,−.2,−.2,−.2,.9273929928037537,1.8].

The first direction a has a+0=1/2 and a−8=−8/5, all other entries zero. The sole repair b has b+0=7/10,b+1=2/5,b−8=−8/5, all other entries zero. For v=a or b and 0≤t≤1, D±,v(t) is the radial solid about c± with radius6+sum_j(beta3±,j+t v±,j)B_j(omega3). Let f±,v(t) be the actual outgoing sound-soft far field, normalized by u^s(x)=exp(i|x|)f(x/|x|)/|x|+O(|x|^-2), and Delta_v(t)=f+,v(t)−f−,v(t) in L2(S2,dS). Both paths have the same Delta0 at t=0. Set J(t)=||Delta_b(t)||².

Both entire paths remain in the coefficient box[−1/5,9/5]^18. They consist of distinct real-analytic one-sided solids, strictly star-shaped about0, with connected own and common exteriors, support in B10, common inner core closed B_(7/2), union containing closed B5, and reach>3/20. The fixed balls closed B_(1/4)(±(15/2)e3) have respective own clearance≥1/20 and opposite clearance≥29/20.

At both endpoints the positive-axis directed origin-radial defect is18/5>pi. The opposite negative-axis defects are338714675663511271/10^17>pi for a and318714675663511271/10^17>pi for b. Thus both full directed radial widths exceed pi. Each additional maximum-material-speed integral is exactly8/5.

For the COMPLETE actual fields, the exact certificates prove

14.95<||Delta0||<14.98;

||Delta_a(1)||>15.1 and ||Delta_a(1)||−||Delta0||>0.1;

−19<J'(0)<−18.5;

15.4<||Delta_b(1)||<15.55;

||Delta_b(1)||−||Delta0||>0.4 and J(1)−J(0)>12;

4.1<||Delta_b(1)−Delta0−Delta_b'(0)||<4.25.

Consequently J has a minimum at an interior point of(0,1), and J''(t)>30 at some t in(0,1). These are statements along the specified real physical path, not stationarity or curvature claims in every shape direction. Neither endpoint is an equal-far-field pair. Passing the two width tests is not asserted sufficient for a resonant eigenspace or full physical matching.


# COMPLETE FIXED-DOMAIN MULTIPLIER AND GEOMETRY FOUNDATIONS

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






# COMPLETE FOUNDATION REPAIR

# Complete Hankel and complex-neighborhood foundations

This is an explicit carrying-text repair for the frozen A1 first packet and its follow-through. The frozen packet is preserved unchanged. Its copied AppendixF referred to an amplitude identity in a missing Section5; the interval programs used the reciprocal bound below. This addendum supplies the complete identity and proof, and the complete geometric/Legendre Cauchy bounds. No prior verdict or sampled check substitutes for this proof.

## Lemma 1: exact outgoing radial polynomial and positive amplitude

For every integer n≥0 and real z>0, define the outgoing spherical Hankel solution

h_n(z)=e^(iz) sum_(m=0)^n i^(m−n−1) A_nm z^(−m−1),

A_nm=(n+m)!/[2^m m!(n−m)!].

It solves z²h''+2zh'+[z²−n(n+1)]h=0, with outgoing leading coefficient(−i)^(n+1). This follows by substituting the displayed finite sum: successive inverse-power coefficients obey A_n,m+1/A_nm=(n+m+1)(n−m)/(2(m+1)); at m=n the recurrence terminates. The initial two solutions are h0=−ie^(iz)/z and h1=−e^(iz)(z^-1+iz^-2). The finite formula obeys h_(n+1)=(2n+1)h_n/z−h_(n−1), as direct factorial coefficient comparison shows.

This also identifies the functions used by the certificate code. Its regular j_n Frobenius series has initial values j0=sin(z)/z and j1=sin(z)/z²−cos(z)/z and obeys the same three-term recurrence, verified termwise in its convergent series. Its y0=−cos(z)/z and y1=−cos(z)/z²−sin(z)/z are continued by that recurrence. Hence j_n+iy_n agrees with the finite h_n above by induction. No unproved convention change of Hankel normalization is used.

The exact positive identity is

|h_n(z)|²=z^-2 sum_(m=0)^n [(n+m)!/(n−m)!] binom(2m,m)/(2z)^(2m).       (H)

Here is a proof. Put v=zh_n, L=n(n+1), and S=v conjugate(v) on the positive real axis. The radial ODE becomes v''+(1−L/z²)v=0. Differentiate S three times and use this real-coefficient ODE for v and its conjugate. The result is

S'''+4(1−L/z²)S'+4L S/z³=0.

The finite expression for h_n implies that S is a polynomial in z^-1 with constant1 and degree2n. Only even powers survive: in the coefficient with indices m,l, the phase is i^(m−l); pairing the conjugate term gives zero when m−l, equivalently m+l, is odd. Thus S=sum_(m=0)^n c_m z^-2m with c0=1. Comparing the coefficient of z^(-2m−3) in the differential identity gives

c_(m+1)=[(2m+1)(L−m(m+1))/(2(m+1))]c_m.

Solving this recurrence yields

c_m=[(n+m)!/(n−m)!] binom(2m,m)/2^(2m),

which proves(H). Every c_m is nonnegative, c0=1, and

c_n=[(2n)!/(2^n n!)]²=((2n−1)!!)^2,

with(−1)!!=1. Therefore h_n(z) never vanishes for real z>0 and

1/|h_n(z)|≤min(z,z^(n+1)/(2n−1)!!).                            (I)

In particular the exact bound used by every retained-mode certificate is

1/|h_n(6)|≤min(6,6^(n+1)/(2n−1)!!), n=0,...,72.

The proof actually covers all n; it does not rely on a check of73 floating-point values. At a complex radius r with |r|>28/5 and |e^(ir)|<2 the same finite formula gives

|h_n(r)|≤2 sum_m A_nm(5/28)^(m+1),

|h_n'(r)|≤2 sum_m A_nm(5/28)^(m+1)[1+5(m+1)/28].              (D)

The second inequality follows by differentiating each e^(ir)r^(−m−1) term. Combining(D) with(I) justifies exactly the radial-polynomial and radial-derivative majorants in interval_support.py and current_wall_certificate.py. This is a radial derivative at fixed angle.

## Lemma 2: complete complex radius and exponential bounds

Let r(mu)=6+sum_(j=0)^8 beta_j binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j), with every REAL beta_j in[−1/5,9/5]. On the real interval[-1,1], Bernstein positivity and partition of unity imply29/5≤r≤39/5.

Let rho=1/64, and let z have distance at most rho from[-1,1]. Choose mu0 in[-1,1] with |z−mu0|≤rho. Then

|1+z|+|1−z|≤2+2rho.

By the binomial theorem the sum of absolute degree-m Bernstein basis values is at most(1+rho)^m. The polynomial derivative identity is

r'(z)=4 sum_(j=0)^7(beta_(j+1)−beta_j)B_j^7((1+z)/2).

Since |beta_(j+1)−beta_j|≤2, it follows that

|r'(z)|≤8(65/64)^7<9,

where the last inequality is the integer comparison8·65^7<9·64^7. The straight segment from mu0 to z stays in the tube, so

|r(z)−r(mu0)|≤9rho,

|r(z)|≥29/5−9/64=1811/320>28/5.

Because r(mu0) is real, |Im r(z)|≤9/64<1/2. Also

|Im(r(z)z)|≤(39/5)rho+9rho+9rho²<1/2.

For the latter estimate expand r(z)z−r(mu0)mu0 into the two first-order differences and their product, using |mu0|≤1. Thus

|e^(ir(z))|<2, and |e^(ir(z)z)|<2.                             (E)

Indeed both are bounded by e^(1/2)<2; the elementary exponential series gives e<3<4. These estimates hold on the WHOLE closed tube, including complex neighborhoods of both poles. For the radial plane derivative, |z|≤65/64 gives |iz e^(ir(z)z)|<65/32<3, explaining the constant3 in the derivative majorant.

If eta(z)=sum eta_j B_j^8((1+z)/2) and H=max_j|eta_j|, the same absolute binomial identity gives

|eta(z)|≤H(65/64)^8.                                         (V)

Consequently the Cauchy bound used for W+eta partial_r V is valid with

K_defect=K_W+H(65/64)^8 K_(partial_r V).

## Lemma 3: Legendre bound throughout the tube

Let R=5/4. Its Bernstein ellipse has foci±1 and focal-distance sum R+R^-1=41/20. Every point in the radius1/64 tube satisfies

|z−1|+|z+1|≤65/32<41/20,

and hence lies strictly inside that ellipse.

For completeness, on its boundary write z=(w+w^-1)/2 with |w|=R and choose s=(w−w^-1)/2, so s²=z²−1. The polynomial identity

P_n(z)=(1/pi)integral_0^pi(z+s cos theta)^n dtheta

follows by taking generating functions in a parameter t near0: the integral of[1−t(z+s cos theta)]^-1 equals[1−2zt+t²]^-1/2. The integral equality follows by the substitution u=tan(theta/2), giving an elementary integral of a quadratic denominator; equality near t=0 fixes the positive square-root branch. Comparing Taylor coefficients proves the identity, independent of the choice of s.

Now z+s cos theta=((1+cos theta)/2)w+((1−cos theta)/2)w^-1. Its absolute value is at most R, as it is a convex combination of two complex numbers of magnitudes R and R^-1. Therefore |P_n(z)|≤R^n on the ellipse boundary. Since P_n is an entire polynomial, the maximum-modulus principle gives

|P_n(z)|≤(5/4)^n

throughout the filled ellipse and therefore throughout the entire tube. There is no unproved angular-tail assumption in this estimate.

## Cauchy remainders and exact use

If an analytic wall function is bounded by K on a complex disk of radius rho around any real cell midpoint, its Taylor coefficient a_j obeys |a_j|≤K/rho^j by Cauchy's integral formula. With cell halfwidth delta=1/512 and q=delta/rho=1/8, truncation after degree20 has value and derivative tails bounded by

K q^21/(1−q),

(K/rho)q^20(21−20q)/(1−q)^2.

These follow by summing the geometric series and its derivative. They are exactly the expressions in the frozen code and new copies. All arithmetic evaluations already enclose rounding with rational integer endpoints. Lemmas1–3 supply the previously missing analytic justifications for those endpoints; they do not turn any finite optimizer into an exact physical field. The full PDE error transfer in the first A1 PROOF.md remains essential.

Dependency repair scope: this addendum completes the indicated foundational implication for both the frozen first packet and the present departure. It does not claim an independent verifier acceptance, an exact zero endpoint, or that passing radial-width necessary tests is sufficient for physical matching.


# NEW COMPLETE PHYSICAL PROOF

# Complete bounded follow-through for two finite radial departures

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE after first-round closure. The exact C2 proof/result and lead route competition were read with authorization. The first A1 packet remains frozen. No verifier, descendant or new model session has been called.

## 1. Exact physical input and current geometry

Work first at k=1,d=e3, with SAME coefficient-one p(y)=e^(iy3). Each actual total field is p plus its own outgoing scattered field, with zero trace on its whole own wall. The two direct problems are independent; no opposite trace inside a solid is used.

Let c±=±2e3 and B_j(mu)=binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j). The EXACT CURRENT beta3 coefficients, obtained by rational addition from the frozen beta2 and first A1 eta, are

beta3+=[−.08714675663511271,1.2810722682230195,−.2,−.2,−.2,−.2,−.2,−.2,−.2],

beta3−=[−.2,.6055706029476737,−.2,−.2,−.2,−.2,−.2,.9273929928037537,1.8].

Every decimal here denotes the exact written rational. The walls are y=c±+(6+sum beta3±,j B_j(omega3))omega. The new scripts assert exact rational identity with the frozen beta3 geometry and exact decimal-rational identity of its finite trial fields. No refit of the geometry or substitution of a beta2 derivative is made.

The first prescribed departure a has a+0=1/2, a−8=−8/5, all other coefficients0. The ONE authorized compensating repair b has b+0=7/10, b+1=2/5, b−8=−8/5, all other coefficients0. Each path is beta3+t a or beta3+t b,0≤t≤1. No further shape-control direction was tried.

## 2. Whole legal paths, exact two-sided radial-width witnesses, and cost

The current and both endpoint coefficient vectors lie in[−1/5,9/5]^18. Convexity proves the same for each ENTIRE coefficient segment. The complete Bernstein geometry argument copied in the frozen CARRYING_FOUNDATIONS.md therefore applies at every t: radii between29/5 and39/5; |grad_S r|≤8; one-sided real-analytic radial solids; strict star-shapedness about0; individual/common exteriors connected; support inside B10; both contain closed B_(7/2), the union contains closed B5; reach>3/20; and the fixed balls P±=closed B_(1/4)(±(15/2)e3) have own clearance≥1/20 and opposite clearance≥29/20. Thus each pair remains distinctly admissible, not merely a formal boundary perturbation.

For clarity the star-shapedness check is global: at x=ce3+r omega, an outward nonunit normal is omega−(r'/r)(e3−mu omega), and x·n≥r−2−16/r≥151/145>0. The origin lies inside. Every radial crossing is therefore outward and transverse, which rules out a second crossing and gives a unique origin-radial function rho. This is not an assumed local-to-global continuation.

At the positive origin pole, rho+(e3)=2+6+beta+8 and rho−(e3)=−2+6+beta−8. Both prescribed endpoints have beta+8=−1/5 and beta−8=1/5. Hence

rho+(e3)−rho−(e3)=18/5.

At the negative origin pole, rho−(−e3)=2+6+beta−0 and rho+(−e3)=−2+6+beta+0. Therefore the opposite directed defects are respectively

338714675663511271/10^17=3.38714675663511271, for a,

318714675663511271/10^17=3.18714675663511271, for b.

All three rational numbers exceed22/7 and hence pi. One completely elementary proof of pi<22/7 is

22/7−pi=integral_0^1 x^4(1−x)^4/(1+x²) dx>0;

polynomial division gives the integrand x6−4x5+5x4−4x2+4−4/(1+x²), which integrates to that expression. Thus BOTH full directed widths, being suprema that include these poles, are strictly greater than pi. This only passes C2's NECESSARY width tests. It does not prove lambda1≤1, a resonant eigenspace, full Cauchy matching or equal far fields. Angular energy and all other obstructions remain possible.

The maximum of the two material speeds |partial_t X±(omega,t)| is EXACTLY8/5 throughout either segment. Bernstein positivity bounds the plus speeds by1/2 and7/10 respectively, while the minus speed(8/5)B8 reaches8/5 at its north pole. Therefore each additional maximum-material-speed integral is exactly8/5, and the old same-path cumulative upper bound becomes

4.512376066+1.6=6.112376066.

This is the prescribed local-center material cost. C2's origin-radial sum-speed cost is a different quantity; no unjustified conversion is made. Pole displacements alone give lower bounds2.1 and2.3 on the sums of the two origin-radial endpoint L-infinity departures from beta3, respectively.

## 3. Complete current derivative and physical error transfer

All following fields and operators are at CURRENT beta3. Write U=V+e, where V is the exact stored finite outgoing trial plus the original plane wave and e is the complete outgoing Dirichlet solution with whole-wall trace−V. Thus no boundary feedback has been deleted. With radius about the own center, the exact derivative for a real radial zeta is the outgoing solution w with whole-wall trace−zeta U_r. This follows by pulling back the fixed-domain variational problem and differentiating U_t(c+(r+t zeta)omega)=0. Fixed exterior uniqueness and the norm-small inverse theorem justify the derivative, and local elliptic regularity gives the complete smooth wall trace. The same argument gives C2 dependence along the entire compact legal segment by applying it at each t.

More explicitly, at any segment parameter t0 extend the smooth velocity to an ambient vector field v that is zero near a fixed enclosing sphere. The diffeomorphism T_s=Id+s v maps the wall at t0 to the wall at t0+s for sufficiently small s. On the fixed annulus, pullback changes the gradient and mass coefficients to det(DT_s)DT_s^(-1)DT_s^(-T) and det(DT_s), respectively. These are analytic in s in every fixed smooth coefficient norm. The outer outgoing map is unchanged. The fixed inverse from the carrying foundations and its local Neumann series therefore give an analytic inverse and analytic total solution in H1. Interior elliptic regularity in the unchanged exterior collar gives analytic dependence of the far field in L2(S2). Thus J(t)=||Delta(t)||² is real analytic locally at every t in[0,1], in particular C2 on the whole segment. This argument requires no uniform inverse over all possible shapes.

For an outgoing field with smooth trace g, the complete multiplier estimate on this family is

||partial_nu E_D(g)||_2≤8||grad_Gamma g||_2+7||g||_2.             (1)

Its full outgoing divergence/Green proof and fixed-domain foundations are reproduced in the frozen CARRYING_FOUNDATIONS.md; the newly supplied ADDENDUM_FOUNDATION_REPAIR.md supplies the formerly missing Hankel and complex-neighborhood derivations explicitly. No historical verdict is a premise.

The signed Green representation and bilinear reciprocity with the current scattered test plane at direction−theta imply

F_D(g)(theta)=(1/4pi)integral_Gamma g q_D,−theta,

where q_D,−theta is the COMPLETE current total normal derivative for test incidence e^(−iy·theta). To check the sign, apply the outgoing bilinear Green identity to E_D(g) and the test scattered field with trace−e^(−iy·theta); it replaces −integral e^(−iy·theta)partial_nu E_D(g) by integral g partial_nu s_D,−theta. Both boundary terms remain accounted for.

Since the test plane and its surface gradient have norms≤sqrt(A), (1) gives ||q_D,−theta||≤16sqrt(A). Cauchy–Schwarz then proves the full operator estimate

||F_D(g)||_L2(S2)≤16sqrt(A/(4pi))||g||_L2(Gamma).              (2)

The test incidences prove an adjoint/operator identity; they do not replace the measured incident wave or grant complex shape controls.

Let b=sup|V| and b1=sup|d_mu(V composed with the whole wall)|. The metric gives ||grad_Gamma V||≤sqrt(A)b1/(29/5). With A<512pi, signed Green representation and(1) give

||e^infinity||<512[(40/29)b1+8b].                             (3)

Moreover e|Gamma=−V implies ||e_r||≤||e_n||+||grad_Gamma V||≤9||grad_Gamma V||+7||V||. For ANY outgoing derivative trial W put bW=sup|W+zeta V_r| and H=||zeta||infinity. The complete derivative error w−W has trace−(W+zeta V_r)−zeta e_r. Combining(2),(3)'s metric bound and16A/sqrt(4pi)<8192 gives

||w^infinity−W^infinity||<8192[bW+H((45/29)b1+7b)].            (4)

This proves the same current-field bound anew at beta3; no beta2 normal derivative is used. The current full-real adjoint is correspondingly ∓Re[q±q_Z±,psi]/(4pi) against normal controls, with each Herglotz test field Z solved on its own CURRENT obstacle. The formula follows from(2)'s exact kernel and real pairing, as in the first A1 derivation.

## 4. Exact computations and whole-field scope

departure_response.py and repair_response.py reconstruct both current beta3 trials and freshly solve all current Bernstein derivative trial sources. The prescribed controls, not optimizer output, select the aggregate derivatives. Each path is re-solved at t=1/1000,1/2,1. The first source/log/output are preserved when the one repair is tested. The finite diagnostics were:

first a: half-J slope−4.1449438285, derivative norm4.7361437584, full finite endpoint norm15.2007297752, remainder1.5431920397;

repair b: half-J slope−9.3969408405, derivative norm8.2876030433, full finite endpoint norm15.4772128456, remainder4.1638629513.

The base trial norm is14.9635457875. Both paths initially decrease in the small-t diagnostics, but their full endpoints increase. These finite outputs alone prove no physical claim.

The lead later requested one narrowly specified additional diagnostic at EXACT t=3/4 on the SAME repaired segment. Existing samples did not include it. The separately preserved three_quarter_response.py and THREE_QUARTER_RESPONSE.json re-solve both finite fields there, giving trial norm15.149237805370122 and trial nonlinear remainder2.3640121399149403. Its positive axis defect is16/5 and its negative axis defect is3.36214675663511271; both exceed22/7. Thus this particular beyond-screen trial also increases from the starting trial. No whole-wall certificate is asserted for this additional point, and neither it nor endpoint failure excludes a useful interior parameter elsewhere on the same segment.

repair_wall_certificate.py evaluates four COMPLETE whole-wall traces: W+zeta V_r on both current beta3 walls and V_new on both repair endpoint walls. It uses the copied outward2^256 integer arithmetic,512 cells,20th-order complex Taylor jets and the explicit Cauchy tails proved in ADDENDUM_FOUNDATION_REPAIR.md. The only performance change is caching h_n(6) interval constants; they are immutable, so it changes no arithmetic enclosure. No cap, opposite interior trace or actual higher angular mode is dropped. initial_endpoint_certificate.py applies the same full check to the first departure's plus endpoint. Its minus endpoint geometry AND exact trial coefficients are byte/rational-identical to the repair minus endpoint, verified in GEOMETRY_AUDIT.json, so the same minus certificate applies.

repair_norm_certificate.py and initial_norm_certificate.py compute exact all-angle trial norms and real pairings. Finite far polynomials retain both the incidence and outgoing translation phases. All polynomial moments and e^(−4i mu) moments are integrated outward with the complete100-term exponential remainder. Their output includes all observation directions, not angular samples.

For explicit normalization, let P±(mu)=sum_(n=0)^72 c±,n(−i)^(n+1)P_n(mu)/h_n(6). Then the exact trial far difference is e^(2i)e^(−2i mu)P+(mu)−e^(−2i)e^(2i mu)P−(mu). Its squared L2 norm is2pi times the integral from−1 to1 of |P+|²+|P−|²−2Re[e^(4i)e^(−4i mu)P+ conjugate(P−)]. The norm code computes the polynomial terms exactly outward. For each mixed monomial mu^r,0≤r≤144, the exponential Taylor polynomial through degree100 is integrated term by term, using integral mu^q=0 for odd q and2/(q+1) for even q. Its omitted absolute contribution is at most2·81·4^101/101!, because e^4<3^4=81. Thus no omitted angular mode or quadrature rule is a premise. The same operation on sums and differences of trial coefficients encloses the derivative, linear prediction and nonlinear remainder. The real pairing is recovered by polarization.

All scalar intervals have integer endpoints divided by2^256. Addition is exact at this scale, multiplication and division round down/up using integer floor/ceiling, square roots use integer square roots, and complex intervals are rectangular pairs. exp(iq),q=4 or6, is enclosed by its degree100 Taylor polynomial with absolute remainder3^q q^101/101!. The regular spherical Bessel series for j_n(6) is summed through index100; the remaining alternating terms decrease in magnitude because their successive ratio is36/[2m(2n+2m+1)]<1 for m≥101, so the next term bounds the tail. The y_n initial sine/cosine values and three-term recurrence are exact operations on these intervals; the foundation addendum identifies their sum with the same h_n used in the analytic majorant. The pi interval is16arctan(1/5)−4arctan(1/239), each arctangent summed through index159 with next-term bound. To verify the identity, tan(4arctan(1/5))=120/119; subtracting arctan(1/239) gives tangent1 and an angle in(0,pi/2), hence pi/4. These observations prove the arithmetic and analytic enclosure rules implemented in norm_support.py and interval_support.py.

assemble_repair_bounds.py imports the exact prior beta3 whole-wall bounds (the two endpoint records of the frozen first A1 certificate). Their underlying coefficients and geometry are exactly unchanged, as GEOMETRY_AUDIT.json verifies. Formula(3) bounds the current physical response error E0 and each new endpoint error E1. Formula(4) bounds the fresh repair derivative error EA. If Delta_trial and Wtrial denote the finite far-field differences, then

|Re<Delta,A zeta>−Re<Delta_trial,Wtrial>|≤E0||Wtrial||+(||Delta_trial||+E0)EA.

The actual nonlinear remainder differs from its finite counterpart by at most E1+E0+EA. Current/endpoint norms are enclosed by triangle inequalities, and their positive squared enclosures give the actual squared-norm cost. All exact outward checks have now completed successfully; ACTUAL_REPAIR_BOUNDS.json contains the enclosing integer numerators and true threshold comparisons.

## 5. First failure and precise remaining physical arrow

The invalid implication is: a legal direction with negative CURRENT first variation, plus endpoints beyond both necessary radial-width thresholds, must remain a decreasing or near-matching finite correction. The two actually executed trials oppose this implication; the completed exact physical certificate settles the specified repaired path below. This is a failure of these exact finite departures, not a theorem excluding all endpoints beyond the thin-defect envelope.

The first open physical arrow is still a legal beyond-barrier continuation with enough actual full-data contraction and controlled geometry to reach a distinct exact same-data pair, or a further physical obstruction excluding such endpoints. Neither crossing the width threshold nor this failed compensation resolves the original arbitrary-obstacle alternative.

## 6. Reproduction and source exposure

Use only the existing installed Python interpreter. All new scripts/data/logs are in focus_departure. Run geometry_audit.py, repair_wall_certificate.py, initial_endpoint_certificate.py, repair_norm_certificate.py, initial_norm_certificate.py, then assemble_repair_bounds.py. The source selectors and original/frozen files are read-only. The exact input fixtures and full source are retained; no install, service edit, Git/Goal operation, verifier call, descendant or model session occurred.

The native theorem search for Hankel/Legendre majorants returned an inapplicable Legendre coefficient-decay result and an unrelated theorem; neither was imported. Primary DLMF10.49 confirmed the outgoing coefficient convention, but every used bound has a complete proof in the addendum. C2's full proof was read after closure and is used only to interpret the necessary width tests; the pole inequalities themselves are established above without its numerical width certificate.

## 7. Completed actual-field certificates and the path turnaround

The four repair wall rows, the additional first-departure plus row, both all-angle integrations and the exact geometry/identity audit have completed. Every threshold check in assemble_repair_bounds.py is true, including both initial-departure checks. Exact interval endpoints are the stored integer numerators divided by2^256; the following rounded displays merely identify their scale.

current_norm: display enclosure[14.96335418466747,14.96373739026422].

derivative_norm: display enclosure[8.285175280180267,8.290030806447856].

J_prime: display enclosure[-18.86971435676285,-18.71804900510375].

linear_norm: display enclosure[16.54422882507394,16.54946755693827].

endpoint_norm: display enclosure[15.47657550715688,15.47785018399647].

nonlinear_remainder_norm: display enclosure[4.160606246991289,4.167119655695219].

norm_increase: display enclosure[0.5128381168926599,0.5144959993289999].

J_increase: display enclosure[15.61095274393678,15.66187786243407].

First-departure endpoint: display enclosure[15.20069942714229,15.20076012332771]; actual norm increase display enclosure[0.2369620368780715,0.2374059386602411]. Its initial negative slope remains a finite diagnostic here; only the repair's initial derivative has been promoted by a complete physical derivative certificate.

For the repair, the exact comparisons give J'(0)<−18.5 and J(1)−J(0)>12. Continuity on[0,1] gives a minimizer, strict initial descent excludes0, and J(1)>J(0) excludes1. Thus a minimum occurs in(0,1). The ordinary mean-value theorem gives t1 in(0,1) with J'(t1)=J(1)−J(0)>12. Applying it to J' on[0,t1] gives t2 in(0,t1) with J''(t2)=(J'(t1)−J'(0))/t1>30.5, in particular>30. Section3 proved the required actual C2 dependence. This locates no particular t2 and asserts no global shape-space minimum.

## 8. Scoped main theorem

## statement

RH_MODE=RETHLAS_ONLY. This is a scoped physical calculation and theorem, not the original all-obstacle uniqueness/counterpair alternative.

Set k=1,d=e3 and use the same coefficient-one incident plane wave p(x)=exp(ix3). Put c±=±2e3 and B_j(mu)=binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j). Every written decimal below is an exact rational.

beta3+=[−.08714675663511271,1.2810722682230195,−.2,−.2,−.2,−.2,−.2,−.2,−.2];

beta3−=[−.2,.6055706029476737,−.2,−.2,−.2,−.2,−.2,.9273929928037537,1.8].

The first direction a has a+0=1/2 and a−8=−8/5, all other entries zero. The sole repair b has b+0=7/10,b+1=2/5,b−8=−8/5, all other entries zero. For v=a or b and 0≤t≤1, D±,v(t) is the radial solid about c± with radius6+sum_j(beta3±,j+t v±,j)B_j(omega3). Let f±,v(t) be the actual outgoing sound-soft far field, normalized by u^s(x)=exp(i|x|)f(x/|x|)/|x|+O(|x|^-2), and Delta_v(t)=f+,v(t)−f−,v(t) in L2(S2,dS). Both paths have the same Delta0 at t=0. Set J(t)=||Delta_b(t)||².

Both entire paths remain in the coefficient box[−1/5,9/5]^18. They consist of distinct real-analytic one-sided solids, strictly star-shaped about0, with connected own and common exteriors, support in B10, common inner core closed B_(7/2), union containing closed B5, and reach>3/20. The fixed balls closed B_(1/4)(±(15/2)e3) have respective own clearance≥1/20 and opposite clearance≥29/20.

At both endpoints the positive-axis directed origin-radial defect is18/5>pi. The opposite negative-axis defects are338714675663511271/10^17>pi for a and318714675663511271/10^17>pi for b. Thus both full directed radial widths exceed pi. Each additional maximum-material-speed integral is exactly8/5.

For the COMPLETE actual fields, the exact certificates prove

14.95<||Delta0||<14.98;

||Delta_a(1)||>15.1 and ||Delta_a(1)||−||Delta0||>0.1;

−19<J'(0)<−18.5;

15.4<||Delta_b(1)||<15.55;

||Delta_b(1)||−||Delta0||>0.4 and J(1)−J(0)>12;

4.1<||Delta_b(1)−Delta0−Delta_b'(0)||<4.25.

Consequently J has a minimum at an interior point of(0,1), and J''(t)>30 at some t in(0,1). These are statements along the specified real physical path, not stationarity or curvature claims in every shape direction. Neither endpoint is an equal-far-field pair. Passing the two width tests is not asserted sufficient for a resonant eigenspace or full physical matching.

## proof

Sections1–2 prove the exact input, legal geometry, width witnesses and material cost. Section3 proves the full physical derivative and residual-to-field estimates, using the complete carrying foundations and the explicit repaired Hankel/complex-tube lemmas. Sections4 and7 supply the executed outward interval certificates and all threshold comparisons. The last paragraph of Section7 proves the interior-turnaround conclusion. This proves exactly the scoped statement, without resolving the original input.


# Complete executable source: interval_support.py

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
# Source loading moved to caller; all interval arithmetic preserved.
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


# Complete executable source: norm_support.py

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

```


# Complete executable source: repair_wall_certificate.py

```python
"""Outward rational whole-wall certificate for current derivative and new endpoint."""
from interval_support import *
import sys
from functools import lru_cache
hconstants=lru_cache(maxsize=None)(hconstants)
data=json.loads((out/'REPAIR_RESPONSE.json').read_text(encoding='utf-8'))
def decode(z):return [C(dec(c[0]),dec(c[1])) for c in z]
def jets(beta,x0,co,wco=None,eta=None):
 M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 xj=jc(x0);xj[1]=C(1)
 rj=radial_jet(pw,x0);ir=ji(rj);eir=je(js(rj,C(0,1)))
 p=je(js(jm(rj,xj),C(0,1)))
 R=[js(jm(eir,ir),C(0,-1)/hc[0]),js(jm(eir,ja(ir,js(jm(ir,ir),C(0,1)))),-C(1)/hc[1])]
 Ps=[jc(1),xj]
 for n in range(1,M):
  R.append(ja(js(jm(ir,R[-1]),(2*n+1)*hc[n]/hc[n+1]),js(R[-2],-hc[n-1]/hc[n+1])))
  Ps.append(js(ja(js(jm(xj,Ps[-1]),2*n+1),js(Ps[-2],-n)),I.rat(1,n+1)))
 if wco is None:
  val=p
  for n in range(M+1):val=ja(val,js(jm(R[n],Ps[n]),co[n]))
  return val
 ur=js(jm(xj,p),C(0,1));wv=jzero()
 for n in range(M+1):
  dr=jm(ja(jc(C(0,1)),js(ir,-1)),R[0]) if n==0 else ja(js(R[n-1],hc[n-1]/hc[n]),js(jm(ir,R[n]),-(n+1)))
  ur=ja(ur,js(jm(dr,Ps[n]),co[n]));wv=ja(wv,js(jm(R[n],Ps[n]),wco[n]))
 epw=radial_power(eta);epw[0]=epw[0]-6
 ej=radial_jet(epw,x0)
 return ja(wv,jm(ej,ur))
def radial_derivative_majorant(co):
 K=I(3)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):
   term=I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
   pol=pol+term*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K
records=[];start=time.time()
for mode in ['derivative','endpoint']:
 for side in range(2):
  if mode=='derivative':
   beta=[dec(v) for v in data['current_beta_strings'][side*9:(side+1)*9]]
   co=decode(data['base'][side]['coeffs']);wco=decode(data['selected_derivative_coeffs'][side]);eta=[dec(v) for v in data['eta_rational'][side*9:(side+1)*9]]
   etaH=max(Fraction(v) if Fraction(v)>=0 else -Fraction(v) for v in data['eta_rational'][side*9:(side+1)*9])
   etaK=dec(str(etaH))*I.rat(65**8,64**8)
   K=cauchy_bound(wco,hconstants(len(wco)-1))-2+etaK*radial_derivative_majorant(co)
  else:
   row=data['rows'][-1];beta=[dec(v) for v in row['beta_rational'][side*9:(side+1)*9]];co=decode(row['shapes'][side]['coeffs']);wco=None;eta=None
   K=cauchy_bound(co,hconstants(len(co)-1))
  ratio=I.rat(64,CELLS);rem=K*power(ratio,NJ+1)/(1-ratio)
  drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
  mv=0;md=0;delta=I.rat(1,CELLS)
  for cell in range(CELLS):
   x0=I.rat(2*cell+1-CELLS,CELLS);val=jets(beta,x0,co,wco,eta)
   vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
   db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
   mv=max(mv,vb.h);md=max(md,db.h)
  rec={'mode':mode,'side':['plus','minus'][side],'K':K.record(),'sup_value':I(0,mv,True).record(),'sup_dmu':I(0,md,True).record(),'tail_value':rem.record(),'tail_dmu':drem.record(),'elapsed_seconds':time.time()-start}
  records.append(rec);print(json.dumps(rec),flush=True)
  (out/'REPAIR_WALL_CERTIFICATE.json').write_text(json.dumps({'scope':'outward integer rational Taylor jets whole meridian incl poles and complex Cauchy tails','records':records},indent=2),encoding='utf-8')

```


# Complete executable source: base_wall_certificate_reproducer.py

```python
"""Optional standalone rerun of the unchanged beta3 base wall certificates.

This wrapper supplies a self-contained reproduction path from the retained
REPAIR_RESPONSE.json base coefficients. It is not claimed as a new executed run.
"""
from pathlib import Path
p=Path(__file__).resolve().parent
source=(p/'repair_wall_certificate.py').read_text(encoding='utf-8')
assert "for mode in ['derivative','endpoint']:" in source
assert "row=data['rows'][-1];beta=" in source
source=source.replace("for mode in ['derivative','endpoint']:","for mode in ['endpoint']:")
source=source.replace("row=data['rows'][-1];beta=","row={'beta_rational':data['current_beta_strings'],'shapes':data['base']};beta=")
source=source.replace('REPAIR_WALL_CERTIFICATE.json','BASE_WALL_RECHECK.json')
exec(compile(source,str(p/'base_wall_certificate_reproducer.py'),'exec'))

```


# Complete executable source: initial_endpoint_certificate.py

```python
"""Outward rational whole-wall certificate for current derivative and new endpoint."""
from interval_support import *
import sys
from functools import lru_cache
hconstants=lru_cache(maxsize=None)(hconstants)
data=json.loads((out/'DEPARTURE_RESPONSE.json').read_text(encoding='utf-8'))
def decode(z):return [C(dec(c[0]),dec(c[1])) for c in z]
def jets(beta,x0,co,wco=None,eta=None):
 M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 xj=jc(x0);xj[1]=C(1)
 rj=radial_jet(pw,x0);ir=ji(rj);eir=je(js(rj,C(0,1)))
 p=je(js(jm(rj,xj),C(0,1)))
 R=[js(jm(eir,ir),C(0,-1)/hc[0]),js(jm(eir,ja(ir,js(jm(ir,ir),C(0,1)))),-C(1)/hc[1])]
 Ps=[jc(1),xj]
 for n in range(1,M):
  R.append(ja(js(jm(ir,R[-1]),(2*n+1)*hc[n]/hc[n+1]),js(R[-2],-hc[n-1]/hc[n+1])))
  Ps.append(js(ja(js(jm(xj,Ps[-1]),2*n+1),js(Ps[-2],-n)),I.rat(1,n+1)))
 if wco is None:
  val=p
  for n in range(M+1):val=ja(val,js(jm(R[n],Ps[n]),co[n]))
  return val
 ur=js(jm(xj,p),C(0,1));wv=jzero()
 for n in range(M+1):
  dr=jm(ja(jc(C(0,1)),js(ir,-1)),R[0]) if n==0 else ja(js(R[n-1],hc[n-1]/hc[n]),js(jm(ir,R[n]),-(n+1)))
  ur=ja(ur,js(jm(dr,Ps[n]),co[n]));wv=ja(wv,js(jm(R[n],Ps[n]),wco[n]))
 epw=radial_power(eta);epw[0]=epw[0]-6
 ej=radial_jet(epw,x0)
 return ja(wv,jm(ej,ur))
def radial_derivative_majorant(co):
 K=I(3)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):
   term=I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
   pol=pol+term*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K
records=[];start=time.time()
for mode in ['endpoint']:
 for side in range(1):
  if mode=='derivative':
   beta=[dec(v) for v in data['current_beta_strings'][side*9:(side+1)*9]]
   co=decode(data['base'][side]['coeffs']);wco=decode(data['selected_derivative_coeffs'][side]);eta=[dec(v) for v in data['eta_rational'][side*9:(side+1)*9]]
   etaH=max(Fraction(v) if Fraction(v)>=0 else -Fraction(v) for v in data['eta_rational'][side*9:(side+1)*9])
   etaK=dec(str(etaH))*I.rat(65**8,64**8)
   K=cauchy_bound(wco,hconstants(len(wco)-1))-2+etaK*radial_derivative_majorant(co)
  else:
   row=data['rows'][-1];beta=[dec(v) for v in row['beta_rational'][side*9:(side+1)*9]];co=decode(row['shapes'][side]['coeffs']);wco=None;eta=None
   K=cauchy_bound(co,hconstants(len(co)-1))
  ratio=I.rat(64,CELLS);rem=K*power(ratio,NJ+1)/(1-ratio)
  drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
  mv=0;md=0;delta=I.rat(1,CELLS)
  for cell in range(CELLS):
   x0=I.rat(2*cell+1-CELLS,CELLS);val=jets(beta,x0,co,wco,eta)
   vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
   db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
   mv=max(mv,vb.h);md=max(md,db.h)
  rec={'mode':mode,'side':['plus','minus'][side],'K':K.record(),'sup_value':I(0,mv,True).record(),'sup_dmu':I(0,md,True).record(),'tail_value':rem.record(),'tail_dmu':drem.record(),'elapsed_seconds':time.time()-start}
  records.append(rec);print(json.dumps(rec),flush=True)
  (out/'INITIAL_ENDPOINT_PLUS_CERTIFICATE.json').write_text(json.dumps({'scope':'outward integer rational Taylor jets whole meridian incl poles and complex Cauchy tails','records':records},indent=2),encoding='utf-8')

```


# Complete executable source: repair_norm_certificate.py

```python
"""Exact all-angle finite trial norm and real pairing certificate."""
from norm_support import *
data=json.loads((out/'REPAIR_RESPONSE.json').read_text(encoding='utf-8'))
bp,bm=[trialpoly(s) for s in data['base']]
wp,wm=[trialpoly({'coeffs':s}) for s in data['selected_derivative_coeffs']]
ep,em=[trialpoly(s) for s in data['rows'][-1]['shapes']]
b=normpair(bp,bm);w=normpair(wp,wm);lin=normpair(padd(bp,wp),padd(bm,wm));end=normpair(ep,em)
slope=(lin.sq()-b.sq()-w.sq())/2
rem=normpair(padd(ep,pscale(padd(bp,wp),-1)),padd(em,pscale(padd(bm,wm),-1)))
rec={'scope':'all-angle norms and real pairing of exact rational finite trial fields only; actual response controlled by separate whole-wall estimates','current_norm':b.record(),'derivative_trial_norm':w.record(),'linear_trial_norm':lin.record(),'selected_half_J_slope_trial':slope.record(),'endpoint_trial_norm':end.record(),'endpoint_linear_remainder_trial_norm':rem.record()}
(out/'REPAIR_NORM_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print(json.dumps(rec,indent=2))

```


# Complete executable source: initial_norm_certificate.py

```python
"""Exact all-angle finite trial norm and real pairing certificate."""
from norm_support import *
data=json.loads((out/'DEPARTURE_RESPONSE.json').read_text(encoding='utf-8'))
bp,bm=[trialpoly(s) for s in data['base']]
wp,wm=[trialpoly({'coeffs':s}) for s in data['selected_derivative_coeffs']]
ep,em=[trialpoly(s) for s in data['rows'][-1]['shapes']]
b=normpair(bp,bm);w=normpair(wp,wm);lin=normpair(padd(bp,wp),padd(bm,wm));end=normpair(ep,em)
slope=(lin.sq()-b.sq()-w.sq())/2
rem=normpair(padd(ep,pscale(padd(bp,wp),-1)),padd(em,pscale(padd(bm,wm),-1)))
rec={'scope':'all-angle norms and real pairing of exact rational finite trial fields only; actual response controlled by separate whole-wall estimates','current_norm':b.record(),'derivative_trial_norm':w.record(),'linear_trial_norm':lin.record(),'selected_half_J_slope_trial':slope.record(),'endpoint_trial_norm':end.record(),'endpoint_linear_remainder_trial_norm':rem.record()}
(out/'INITIAL_NORM_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print(json.dumps(rec,indent=2))

```


# Complete executable source: assemble_repair_bounds.py

```python
from interval_support import *
d=json.loads((out/'REPAIR_RESPONSE.json').read_text(encoding='utf-8'))
w=json.loads((out/'REPAIR_WALL_CERTIFICATE.json').read_text(encoding='utf-8'))['records']
n=json.loads((out/'REPAIR_NORM_CERTIFICATE.json').read_text(encoding='utf-8'))
old=json.loads((out.parent/'CURRENT_WALL_CERTIFICATE.json').read_text(encoding='utf-8'))['records'][2:]
assert len(w)==4
def read_i(r):return I(int(r['lo_num']),int(r['hi_num']),True)
def upper(r):return I(0,int(r['hi_num']),True)
base_b=[upper(r['sup_value']) for r in old];base_b1=[upper(r['sup_dmu']) for r in old]
Ebase=512*sum((I.rat(40,29)*a+8*b for a,b in zip(base_b1,base_b)),I())
Eder=I()
for side in range(2):
 H=max(abs(Fraction(v)) for v in d['eta_rational'][side*9:(side+1)*9])
 Eder=Eder+8192*(upper(w[side]['sup_value'])+dec(str(H))*(I.rat(45,29)*base_b1[side]+7*base_b[side]))
Eend=512*sum((I.rat(40,29)*upper(r['sup_dmu'])+8*upper(r['sup_value']) for r in w[2:]),I())
bn=read_i(n['current_norm']);wn=read_i(n['derivative_trial_norm']);en=read_i(n['endpoint_trial_norm']);ln=read_i(n['linear_trial_norm']);rn=read_i(n['endpoint_linear_remainder_trial_norm']);sn=read_i(n['selected_half_J_slope_trial'])
pair_error=Ebase*wn+(bn+Ebase)*Eder
actual={'current_norm':bn.enlarge(Ebase),'derivative_norm':wn.enlarge(Eder),'J_prime':2*sn.enlarge(pair_error),'linear_norm':ln.enlarge(Ebase+Eder),'endpoint_norm':en.enlarge(Eend),'nonlinear_remainder_norm':rn.enlarge(Ebase+Eder+Eend)}
actual['norm_increase']=actual['endpoint_norm']-actual['current_norm'];actual['J_increase']=actual['endpoint_norm'].sq()-actual['current_norm'].sq()
def between(z,a,b):return z.l>dec(a).h and z.h<dec(b).l
checks={'current_norm_14_95_to_14_98':between(actual['current_norm'],'14.95','14.98'),'actual_initial_descent_Jprime_minus19_to_minus18_5':between(actual['J_prime'],'-19','-18.5'),'actual_failed_endpoint_15_4_to_15_55':between(actual['endpoint_norm'],'15.4','15.55'),'actual_remainder_4_1_to_4_25':between(actual['nonlinear_remainder_norm'],'4.1','4.25'),'actual_norm_increase_gt_0_4':actual['norm_increase'].l>dec('.4').h,'actual_J_increase_gt12':actual['J_increase'].l>I(12).h}
result={'scope':'Complete actual physical repair departure via whole-wall certificates plus exact all-angle integrals and proved PDE error bounds. Not zero or global obstruction.','errors':{'current':Ebase.record(),'derivative':Eder.record(),'endpoint':Eend.record(),'half_J_pairing':pair_error.record()},'actual':{k:v.record() for k,v in actual.items()},'checks':checks}
initial_path=out/'INITIAL_ENDPOINT_PLUS_CERTIFICATE.json'
if initial_path.exists():
 iw=json.loads(initial_path.read_text(encoding='utf-8'))['records'][0]
 inn=json.loads((out/'INITIAL_NORM_CERTIFICATE.json').read_text(encoding='utf-8'))
 Ei=512*sum((I.rat(40,29)*upper(r['sup_dmu'])+8*upper(r['sup_value']) for r in [iw,w[3]]),I())
 ni=read_i(inn['endpoint_trial_norm']).enlarge(Ei)
 result['initial_failed_departure']={'endpoint_error':Ei.record(),'actual_norm':ni.record(),'actual_increase':(ni-actual['current_norm']).record(),'check_actual_norm_gt15_1':ni.l>dec('15.1').h,'check_actual_increase_gt_0_1':(ni-actual['current_norm']).l>dec('.1').h}
(out/'ACTUAL_REPAIR_BOUNDS.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
if not all(checks.values()):raise SystemExit(2)

```


# Exact input fixture projection

The following exact rational strings are a checked projection of the preserved complete input files. Only unused diagnostics and unselected derivative columns are omitted. The base wall records are the unchanged beta3 endpoint certificates from the frozen first packet, whose proof is the same whole-wall algorithm supplied here. The coefficients and geometry exactly match by GEOMETRY_AUDIT.json.

```json
{"REPAIR_RESPONSE.json":{"M":72,"current_beta_strings":["-8714675663511271/100000000000000000","2562144536446039/2000000000000000","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","6055706029476737/10000000000000000","-1/5","-1/5","-1/5","-1/5","-1/5","9273929928037537/10000000000000000","9/5"],"eta_rational":["7/10","2/5","0","0","0","0","0","0","0","0","0","0","0","0","0","0","0","-8/5"],"base":[{"coeffs":[["-0.0311100702194383","-0.02185351359303"],["0.2045043740369006","0.5191311337285176"],["-0.41114447691484923","0.0893393536396396"],["0.0693509338407761","0.7458564444897019"],["-1.5882702696846493","0.1845346917043204"],["-0.31144096242330666","-1.749489826900744"],["1.5038505428379345","-0.13136283206586463"],["-0.2238113712301378","0.9319706074473995"],["-0.3302195424523153","-0.34850722412198615"],["0.24766678982900167","0.022611357245961906"],["-0.14621775397351805","0.09168873354846051"],["0.03663074806710931","-0.12707113962156583"],["0.042520414966414524","0.08454262446746143"],["-0.05976784592526752","-0.02260384268893443"],["0.040376125173827805","-0.016248155053837796"],["-0.013723589369280786","0.027655315883198552"],["-0.005238352765957397","-0.02154246456502739"],["0.0125068980577389","0.009345991289416513"],["-0.010827439849140726","0.0007014355924717104"],["0.0054181559694465595","-0.005396041500119692"],["-0.0004538264781701342","0.0054728900585210285"],["-0.002219052712488187","-0.0032414348225762854"],["0.002647522729506731","0.000788548781647945"],["-0.0017787415315984436","0.0007655244259059125"],["0.0006160501129583259","-0.0012340516619086834"],["0.00022023498055285856","0.0009684831062090989"],["-0.000553501353366672","-0.0004429160528590929"],["0.0004992748033092126","-7.667530149308222e-07"],["-0.00027167887202381944","0.00022469582641684039"],["4.7815015451333e-05","-0.00024813351089834744"],["8.477069232449785e-05","0.0001610689206407264"],["-0.00011841504257155458","-5.287931105050551e-05"],["8.86098525274925e-05","-2.3011792943861106e-05"],["-3.844217334915886e-05","5.247878286442516e-05"],["-2.2482389058200155e-06","-4.676456278768065e-05"],["2.209496678649459e-05","2.5447644071006708e-05"],["-2.3542634908291515e-05","-4.589411102216869e-06"],["1.5059028766955561e-05","-7.847248915247397e-06"],["-4.838384133154465e-06","1.1124216411197158e-05"],["-2.2733803817027574e-06","-8.452676374804816e-06"],["5.024267074937024e-06","3.790683309101798e-06"],["-4.476865415485863e-06","7.006799512920609e-08"],["2.456933918839638e-06","-2.0190540211703407e-06"],["-4.6850503115629937e-07","2.233402034250017e-06"],["-7.325537705140137e-07","-1.4772148910481902e-06"],["1.065148788136211e-06","5.172809827026172e-07"],["-8.240365894126643e-07","1.75431005279358e-07"],["3.819374213070423e-07","-4.6332406821444776e-07"],["-7.391933654833347e-09","4.3238004899399663e-07"],["-1.880262261544635e-07","-2.4973286908490556e-07"],["2.1613955248455803e-07","5.9581313455003295e-08"],["-1.4744371723619187e-07","6.119430840226253e-08"],["5.538830812529667e-08","-9.9822205824851e-08"],["1.3303910146441373e-08","8.13335043422192e-08"],["-4.358463406088823e-08","-4.0551403596516186e-08"],["4.245949293672791e-08","3.961489692973385e-09"],["-2.558903050151415e-08","1.6402437519402023e-08"],["7.08409041537879e-09","-2.0567861963170347e-08"],["5.153299146111898e-09","1.4778174969303458e-08"],["-9.456083216054865e-09","-6.0982627775887395e-09"],["8.020400266878466e-09","-6.956123511228377e-10"],["-4.197957359107806e-09","3.862115714344016e-09"],["6.446527939062154e-10","-3.924448431234047e-09"],["1.3790000515780494e-09","2.390678945663569e-09"],["-1.8342552440334043e-09","-6.862197254112872e-10"],["1.3328353993669685e-09","-3.898167821188279e-10"],["-5.738323435346325e-10","7.049164684539188e-10"],["8.76805616041771e-12","-5.322349552269418e-10"],["2.306659940540813e-10","2.275397477068658e-10"],["-2.291504147599798e-10","-1.616906234272359e-11"],["1.3449752802043611e-10","-5.38001153877422e-11"],["-5.076587579646722e-11","4.044983990043615e-11"],["1.0173073166940004e-11","-1.2649252941631549e-11"]]},{"coeffs":[["0.03422596959824175","-0.022923997365053805"],["0.04145263676891797","0.5524018603756911"],["-0.22067365961047133","-0.0005309777217369188"],["-0.07216818232705986","0.9358230607505006"],["-1.6845754704671634","-0.06781856753489957"],["-0.022284497136450167","-1.7400119140781785"],["1.372248275580861","-0.0006479688075892055"],["-0.034164415895003984","0.8180733104095683"],["-0.28222192781050914","0.03581620196200123"],["-0.0669674489162291","0.11198109196078744"],["-0.25621674353422863","0.052683562658553076"],["-0.1689599608750533","-0.11292783613820925"],["-0.10496608657776949","-0.097606391225852"],["-0.07345835728177309","-0.1331813606602683"],["-0.0035960820594383457","-0.12067769065101835"],["0.01920458831700296","-0.08671004036268128"],["0.03722639402335997","-0.06585712099670656"],["0.04487645001666352","-0.035419236592812486"],["0.038780644969013366","-0.015360140558000201"],["0.03272679155036662","-0.0017306109983326265"],["0.023243871177540416","0.007656006358760508"],["0.014594005508607432","0.010777355076914345"],["0.008010635505745638","0.011561587636781832"],["0.002769249372583469","0.010241546450297245"],["-0.0003196831617084129","0.007951772165474788"],["-0.002057680840926712","0.005696774150744771"],["-0.002748323277192942","0.0035603506541980853"],["-0.0026958243401448774","0.0019249947996004396"],["-0.002323510530245559","0.0007636440623731117"],["-0.0017783350953520071","1.3123796219628442e-05"],["-0.0012359482009999766","-0.0003810855604538906"],["-0.000773373333150583","-0.0005465152321157264"],["-0.0004114136602133779","-0.0005561287747368523"],["-0.00016234421452962982","-0.00048210892875672417"],["-5.102955634438089e-06","-0.0003760779743429012"],["7.965612443998657e-05","-0.0002654551290832806"],["0.00011325302049017785","-0.00016976202759826447"],["0.00011570311448745893","-9.495542976353624e-05"],["0.0001005818721462266","-4.181166493384088e-05"],["7.856295009395299e-05","-7.930599086329785e-06"],["5.593678816046973e-05","1.1205817687340957e-05"],["3.6100655100009134e-05","1.9708831290539248e-05"],["2.061204076616323e-05","2.1436329709770563e-05"],["9.537989986311245e-06","1.935842478647862e-05"],["2.369256706427034e-06","1.553953971136769e-05"],["-1.7359664482022707e-06","1.136257547008983e-05"],["-3.6606659524731896e-06","7.5731757037569834e-06"],["-4.160197642539826e-06","4.521584486284697e-06"],["-3.845056780153748e-06","2.2875670171165234e-06"],["-3.1442719812025603e-06","7.930415496597889e-07"],["-2.3385676662056716e-06","-1.0239665071185426e-07"],["-1.5912200680146309e-06","-5.594443505145588e-07"],["-9.78092947963555e-07","-7.230729242272401e-07"],["-5.213116691940799e-07","-7.102985151861375e-07"],["-2.1008918961784054e-07","-6.076688976728608e-07"],["-1.842767557428292e-08","-4.7261578613591096e-07"],["8.390436436895447e-08","-3.3987572068126043e-07"],["1.254300238148553e-07","-2.2709393700771464e-07"],["1.2952505505254106e-07","-1.4048863342313634e-07"],["1.1372222129310938e-07","-7.949648616574266e-08"],["8.998396088132048e-08","-4.000746461643803e-08"],["6.563494118710806e-08","-1.6733856806605944e-08"],["4.454841433327069e-08","-4.5563035504103845e-09"],["2.8203637190473248e-08","7.652571660208382e-10"],["1.662333598445072e-08","2.3386361121945527e-09"],["9.072160698937496e-09","2.2037408546727776e-09"],["4.542152372835339e-09","1.5294834694900255e-09"],["2.058133025977518e-09","8.728147409608101e-10"],["8.271701121182543e-10","4.191888286754262e-10"],["2.858928829189836e-10","1.6757723447027203e-10"],["8.07835608746789e-11","5.361988437507375e-11"],["1.693591518311061e-11","1.2594968414443043e-11"],["2.0300000999804624e-12","1.6772674968558887e-12"]]}],"selected_derivative_coeffs":[[["-0.10303406369886427","0.07927326806148227"],["0.2660251474074198","-0.23656223414408847"],["-0.3099827085096396","0.3779107911227481"],["0.19822109820005146","-0.45646506177452156"],["0.02614957935085266","0.4024502188208995"],["-0.2289408253106549","-0.1883083904543821"],["0.26471792909778913","-0.09526370274961729"],["-0.11916915550376136","0.27518217332584344"],["-0.06981063329795989","-0.26453370547993676"],["0.17201685386977889","0.12908208394015622"],["-0.1594918532864649","0.01641001522745896"],["0.07958100522319386","-0.09708923258763864"],["0.003968714563494319","0.10189771283775445"],["-0.05233798265862065","-0.060548916426886416"],["0.058985624063600875","0.010426179933871"],["-0.03815721900043878","0.023240088779037247"],["0.010073336550814667","-0.03291459460156695"],["0.010294118709811189","0.024668366777344995"],["-0.017664592296358285","-0.009735188561037925"],["0.014599205744861106","-0.002702571314956685"],["-0.006928222114796992","0.008577997400452645"],["-0.000175768612021337","-0.008370469185345668"],["0.004066451639363643","0.004865561882684971"],["-0.0045942089309164045","-0.0009613269846449821"],["0.0030488045669441926","-0.0015817807615951369"],["-0.000981651205797515","0.002350760198255218"],["-0.0005450879188272649","-0.0018373976143408978"],["0.0011669419824880635","0.0008269396370584883"],["-0.0010467761476303952","5.2883682053677956e-05"],["0.0005691126393236854","-0.0005123692505328985"],["-8.521540393025977e-05","0.0005612499820415984"],["-0.00021157359529799636","-0.0003676335492767765"],["0.0002901914184925843","0.00011852349186587403"],["-0.00021967028647865773","6.294213688199803e-05"],["9.591839535814563e-05","-0.00013674900817946473"],["8.366033072392787e-06","0.00012349306605766877"],["-6.152639886000092e-05","-6.83560828847788e-05"],["6.641763125940412e-05","1.205919778633011e-05"],["-4.336644544793026e-05","2.2998890601315303e-05"],["1.417985233288737e-05","-3.3015342830781e-05"],["7.022688456597834e-06","2.5665783741009807e-05"],["-1.573710824377647e-05","-1.1809928116694447e-05"],["1.4371015865485893e-05","-1.965604661086162e-07"],["-8.111017675851328e-06","6.579334168390272e-06"],["1.6301807631827464e-06","-7.482170010094921e-06"],["2.477857472199512e-06","5.094612641045014e-06"],["-3.7343944284966932e-06","-1.8582030236977662e-06"],["2.9786470660239507e-06","-5.91255981987802e-07"],["-1.4331749807217116e-06","1.679186826938192e-06"],["5.6128116864074835e-08","-1.6202476204499089e-06"],["7.036878961181086e-07","9.692108160827414e-07"],["-8.422185963669566e-07","-2.500423657595494e-07"],["5.949857025102139e-07","-2.3063608392706166e-07"],["-2.355617669678962e-07","3.999440887222679e-07"],["-4.673508780929543e-08","-3.3795664992847835e-07"],["1.7999825391795026e-07","1.7595299785252156e-07"],["-1.826058439971863e-07","-2.240409041949344e-08"],["1.1426780603470204e-07","-6.791882765406446e-08"],["-3.4081467389953944e-08","8.99681856544011e-08"],["-2.171217068208436e-08","-6.727559273857679e-08"],["4.2992441868768465e-08","2.964400552629805e-08"],["-3.760424428818919e-08","1.28265716526871e-09"],["2.0116237460563275e-08","-1.6668943112439872e-08"],["-3.1205071536172124e-09","1.8017019368054157e-08"],["-6.8070811843723004e-09","-1.1738704668557004e-08"],["9.019326637845918e-09","4.225622180129017e-09"],["-6.390070871463869e-09","8.148630476315188e-10"],["2.4995364396713753e-09","-2.6454382297582334e-09"],["2.7100450987254525e-10","2.3328544735208717e-09"],["-1.27537643572648e-09","-1.3115822272994964e-09"],["1.0697125204053955e-09","4.91729932211429e-10"],["-5.113683497055825e-10","-1.0550938664940404e-10"],["1.2789989188525403e-10","5.015864159869691e-12"]],[["-0.0011895819759874474","-0.0018466689751143529"],["1.7896717120510065e-05","-0.00535307310068837"],["0.008087686320953235","-0.004431502464329856"],["0.014949644336259664","0.00811005927186671"],["0.003361447756053887","0.02727873227875291"],["-0.03121182395904734","0.027019695576555775"],["-0.059227928109220396","-0.017284916218004986"],["-0.03340200431198267","-0.09175861576395863"],["0.06394109620309511","-0.14285113332710808"],["0.1979737637267157","-0.12186410710371315"],["0.3095217854185964","-0.024155209303826232"],["0.3572342868930597","0.11542899222830394"],["0.33310590710103155","0.25216838190760266"],["0.25326118856553875","0.3526986045311043"],["0.14401372207700194","0.4008769890457064"],["0.03185635044396828","0.39628026356848123"],["-0.06288215048168212","0.3497016131088259"],["-0.12888564525075444","0.2773415198900159"],["-0.16343401080815553","0.19561875581630653"],["-0.1701141641365495","0.11780485039183444"],["-0.15601932524227735","0.05257890153364897"],["-0.12927174001078773","0.004031925544161953"],["-0.09726703345680121","-0.027459814519065935"],["-0.06570225832488645","-0.04400699244072573"],["-0.038269059916491856","-0.04900094936856218"],["-0.016807063851449727","-0.04614456638548835"],["-0.0017046873540010885","-0.03879999660600943"],["0.0076205470110751435","-0.029639306972671788"],["0.012275433914779891","-0.02053549276761481"],["0.013538325130958737","-0.012615343692609358"],["0.012618854235527888","-0.006400469176463396"],["0.010522449953722198","-0.0019790061489199824"],["0.007997834427190709","0.0008305269464007847"],["0.005541570401565364","0.002344393699362601"],["0.0034356415419056086","0.0029155655457049345"],["0.0017990019046388438","0.002871309177234563"],["0.0006399527287336843","0.0024804215673585894"],["-9.839010410067173e-05","0.0019422606665052155"],["-0.0005029893251734901","0.001389876188000192"],["-0.0006666248897406031","0.000900791050676587"],["-0.0006732075205651166","0.0005106602660083982"],["-0.0005905824867340217","0.0002266821354357968"],["-0.0004685835884965681","3.902519929207103e-05"],["-0.0003403323937542068","-7.043169223313377e-05"],["-0.00022519702816336656","-0.00012206752042431728"],["-0.0001322866812334422","-0.0001348307654351189"],["-6.377567065663998e-05","-0.00012436586532359048"],["-1.768423796150951e-05","-0.00010240846923241097"],["1.0018296362227883e-05","-7.697032157328706e-05"],["2.397068443546779e-05","-5.2938770048639525e-05"],["2.8537732209950916e-05","-3.282578973830758e-05"],["2.7357722116060167e-05","-1.7499095464849187e-05"],["2.3188246422173966e-05","-6.805089103249188e-06"],["1.7937597986380778e-05","-4.844412709234802e-08"],["1.279437384636004e-05","3.6716580353435916e-06"],["8.393957561243011e-06","5.249244530019797e-06"],["4.983238347601533e-06","5.455821294963705e-06"],["2.5626360057497206e-06","4.893146503409169e-06"],["9.970192265377548e-07","3.9899214371622765e-06"],["9.503529585130374e-08","3.0230459570031766e-06"],["-3.393077807500196e-07","2.1495616152973936e-06"],["-4.771649785046081e-07","1.4402516490994229e-06"],["-4.516368001611659e-07","9.097123278614485e-07"],["-3.5557288484003347e-07","5.404844492606665e-07"],["-2.460805022821162e-07","3.0066262994967423e-07"],["-1.5240243954003061e-07","1.5549209996601833e-07"],["-8.467913558606964e-08","7.400550960178998e-08"],["-4.1917445623838406e-08","3.195476185671384e-08"],["-1.8196378042033128e-08","1.2263258677835851e-08"],["-6.737551342805954e-09","4.054851039271491e-09"],["-2.0271868805167617e-09","1.0974884116409314e-09"],["-4.5165904490462386e-10","2.2073617681711033e-10"],["-5.76382346190623e-11","2.5443596667170785e-11"]]],"rows":[{"beta_rational":["61285324336488729/100000000000000000","3362144536446039/2000000000000000","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","6055706029476737/10000000000000000","-1/5","-1/5","-1/5","-1/5","-1/5","9273929928037537/10000000000000000","1/5"],"shapes":[{"coeffs":[["-0.07277415247666645","0.0859040171937909"],["0.30136688447849247","0.21205821673693268"],["-0.48582083084164374","0.5438865044929473"],["0.023158431022996525","0.24240706568581372"],["-1.361537020770789","0.5873956755683041"],["-0.6668345815194574","-1.8968111386409257"],["1.8177287292039976","-0.2924416922634682"],["-0.32849663197888923","1.2802081212068261"],["-0.4599210315702659","-0.6766853136744904"],["0.5055169396698641","0.18847143815690165"],["-0.393165565726155","0.11164090786218804"],["0.17876953533587392","-0.2669212832252775"],["0.026269681584212074","0.24989947287222466"],["-0.1337874494698727","-0.14090421312603085"],["0.146230472621457","0.025840260981958255"],["-0.1008804850098314","0.051185665787963845"],["0.03760313261541716","-0.07854067207280568"],["0.013611663634062998","0.06655473080636419"],["-0.03925952828474805","-0.03568348175129736"],["0.040724941753012556","0.00474077001853928"],["-0.027422002206608665","0.015338290951121191"],["0.010013874989714011","-0.02199276539206928"],["0.0038126034650586777","0.018390563292022603"],["-0.010765638615913828","-0.009946827508738805"],["0.011264614854071606","0.0015193848547857653"],["-0.007759618626230201","0.0040317137319362045"],["0.003056669178494629","-0.005994443036417049"],["0.0007793258978638337","0.005160346783467441"],["-0.0028156788036771724","-0.0029391784993764215"],["0.0031005939846266628","0.0006318051888894386"],["-0.0022458022115418863","0.0009603159185240927"],["0.0009930275252383789","-0.0015981200459104412"],["8.472374092514977e-05","0.0014550403517222092"],["-0.0007037035962355656","-0.0008918959128466771"],["0.0008453372484212439","0.00026195192446980216"],["-0.000654821235333177","0.00020201911285956155"],["0.00032734385999788076","-0.0004151837150180598"],["-2.420622272868661e-05","0.0004085649676255808"],["-0.0001659904494473548","-0.00027219073216776734"],["0.00022680935865178299","0.00010206982471470128"],["-0.0001902572693186892","3.333533762078463e-05"],["0.0001069649427734101","-0.0001041820707529956"],["-2.237523893631864e-05","0.00011337812439386119"],["-3.5810115082998284e-05","-8.251339435210438e-05"],["5.942890279358371e-05","3.743363669502393e-05"],["-5.465924117449614e-05","1.7611524750925134e-06"],["3.430751175247384e-05","-2.4864303011459634e-05"],["-1.1063730721504041e-05","3.087983947197252e-05"],["-6.506989585939227e-06","-2.4666951622419626e-05"],["1.5053807770994297e-05","1.3055212048920545e-05"],["-1.5431979934050688e-05","-1.8819622671846987e-06"],["1.0757237845709831e-05","-5.472771964223396e-06"],["-4.516132977125701e-06","8.18545920387234e-06"],["-6.895709534356893e-07","-7.235380363073512e-06"],["3.6185152450941717e-06","4.377012760858234e-06"],["-4.244732406530784e-06","-1.2736678828037489e-06"],["3.2842335542180333e-06","-9.963325572646372e-07"],["-1.6731374332325193e-06","2.0511764026596728e-06"],["1.8183368250213426e-07","-2.0498904918382945e-06"],["7.658300251243696e-07","1.4242531536467989e-06"],["-1.0909785088016233e-06","-6.286872619996444e-07"],["9.472638972199965e-07","-1.7509718778212793e-08"],["-5.768417264016791e-07","3.79624165393432e-07"],["1.941186595734809e-07","-4.7450408132872724e-07"],["7.468662985664667e-08","3.989851665919683e-07"],["-1.9715763572529732e-07","-2.6048660969034403e-07"],["2.0493207382865307e-07","1.341730177631465e-07"],["-1.5343886887208437e-07","-5.163047778482846e-08"],["9.053169215644953e-08","1.1681154096400348e-08"],["-4.248409738054624e-08","1.217983281716337e-09"],["1.534216127107954e-08","-2.4594642340933965e-09"],["-3.895741064627413e-09","1.0836770599216127e-09"],["5.393125386172038e-10","-2.1119933193856466e-10"]]},{"coeffs":[["0.03323088502523976","-0.024171788035086385"],["0.04126543895745256","0.548597808525578"],["-0.21463595048040532","-0.003579926745294097"],["-0.06111589304622283","0.9431201690556896"],["-1.6843079497066689","-0.044654138239709644"],["-0.052690655124092114","-1.7176803511913032"],["1.3156650480847871","-0.016167629257726385"],["-0.07510237944093957","0.7409409211266289"],["-0.25645043722719846","-0.08211959962356138"],["0.04264553607357651","0.008468925190513532"],["-0.09180306381518573","0.01244591630529155"],["-0.000178898130003739","-0.07581162157968564"],["0.026928331262594717","-0.0012508840826865389"],["0.0029216618264735613","-0.00957293916958145"],["0.019064899680488027","0.00030310519804887284"],["0.0020799095211662478","0.011939018167382917"],["-0.0020645480908650085","0.0024107155958095227"],["-0.0012364767699038432","0.0035215636927333257"],["-0.00379059427899391","0.00039627356780615777"],["-0.0010573507815642908","-0.0014851437918428736"],["-0.0004058691494534234","-0.0006803528345595115"],["8.441600552736635e-05","-0.0009629645395020597"],["0.0006146630934711591","-0.0002797606126836602"],["0.0002951783702885609","5.623267125985619e-05"],["0.000225912998315424","9.87964238480138e-05"],["5.8383256826330005e-05","0.00019611589254779282"],["-5.904562115619456e-05","9.271951776942948e-05"],["-5.2356508746836154e-05","3.996235412239707e-05"],["-5.925243535076964e-05","2.4013006718179134e-06"],["-2.747162020357468e-05","-2.7184832429821033e-05"],["-4.944246029400195e-06","-1.9999445511301667e-05"],["3.7948739791672526e-06","-1.5361885965311756e-05"],["1.0185922987133278e-05","-6.104069762818348e-06"],["6.985534412761143e-06","9.703816216391537e-07"],["3.9311506987973335e-06","2.5758668846680357e-06"],["1.1914293121950293e-06","3.3291344798783302e-06"],["-8.604024114536705e-07","2.0366953649693064e-06"],["-1.1263377358179457e-06","7.916605809265337e-07"],["-1.0421420909251168e-06","4.7250120311925324e-08"],["-5.782114924200696e-07","-4.3076596788881636e-07"],["-1.427544940177153e-07","-4.1284119709052727e-07"],["6.363789652324176e-08","-2.902757193071397e-07"],["1.66433054040068e-07","-1.319829313468321e-07"],["1.3867548346739545e-07","-1.5499527939974204e-09"],["8.007689578508939e-08","4.633095346745844e-08"],["2.845991434750445e-08","5.85157617019388e-08"],["-8.999079172066988e-09","4.1265632766603776e-08"],["-1.99672448107334e-08","1.84534079814385e-08"],["-1.9098455029885244e-08","2.935598228280327e-09"],["-1.1929190938792895e-08","-6.2085441866578404e-09"],["-4.1304586479879165e-09","-7.61686344591103e-09"],["4.5035341426422513e-10","-5.721142231274716e-09"],["2.609267236045935e-09","-2.9437460632563414e-09"],["2.5883725903859517e-09","-5.230375679939379e-10"],["1.6666784929310884e-09","6.595437482307776e-10"],["7.088669400269021e-10","1.0104113340223886e-09"],["-9.280901028853728e-12","8.106311853938662e-10"],["-3.1075698173098675e-10","4.2677135925787105e-10"],["-3.4505920535361353e-10","1.1719605427512216e-10"],["-2.425631839856543e-10","-7.248420235102495e-11"],["-1.0748751925882894e-10","-1.2959371082807673e-10"],["-1.2447007556731658e-11","-1.1042747206804374e-10"],["3.653633768579733e-11","-6.464141572602651e-11"],["4.5548507330683284e-11","-2.0493735144231457e-11"],["3.3490904246825e-11","5.3694939440647305e-12"],["1.696811381913958e-11","1.5012166966124012e-11"],["3.5014222749650277e-12","1.3840000404157265e-11"],["-3.3623180576373596e-12","8.42633835699313e-12"],["-5.101855955168105e-12","3.5226970610721266e-12"],["-4.110548452294636e-12","5.016623805142075e-13"],["-2.2774738186247984e-12","-4.653462852871069e-13"],["-9.419357388815204e-13","-4.656859068344407e-13"],["-2.358480171135982e-13","-2.0273590051754297e-13"]]}]}]},"DEPARTURE_RESPONSE.json":{"M":72,"current_beta_strings":["-8714675663511271/100000000000000000","2562144536446039/2000000000000000","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","6055706029476737/10000000000000000","-1/5","-1/5","-1/5","-1/5","-1/5","9273929928037537/10000000000000000","9/5"],"eta_rational":["1/2","0","0","0","0","0","0","0","0","0","0","0","0","0","0","0","0","-8/5"],"base":[{"coeffs":[["-0.0311100702194383","-0.02185351359303"],["0.2045043740369006","0.5191311337285176"],["-0.41114447691484923","0.0893393536396396"],["0.0693509338407761","0.7458564444897019"],["-1.5882702696846493","0.1845346917043204"],["-0.31144096242330666","-1.749489826900744"],["1.5038505428379345","-0.13136283206586463"],["-0.2238113712301378","0.9319706074473995"],["-0.3302195424523153","-0.34850722412198615"],["0.24766678982900167","0.022611357245961906"],["-0.14621775397351805","0.09168873354846051"],["0.03663074806710931","-0.12707113962156583"],["0.042520414966414524","0.08454262446746143"],["-0.05976784592526752","-0.02260384268893443"],["0.040376125173827805","-0.016248155053837796"],["-0.013723589369280786","0.027655315883198552"],["-0.005238352765957397","-0.02154246456502739"],["0.0125068980577389","0.009345991289416513"],["-0.010827439849140726","0.0007014355924717104"],["0.0054181559694465595","-0.005396041500119692"],["-0.0004538264781701342","0.0054728900585210285"],["-0.002219052712488187","-0.0032414348225762854"],["0.002647522729506731","0.000788548781647945"],["-0.0017787415315984436","0.0007655244259059125"],["0.0006160501129583259","-0.0012340516619086834"],["0.00022023498055285856","0.0009684831062090989"],["-0.000553501353366672","-0.0004429160528590929"],["0.0004992748033092126","-7.667530149308222e-07"],["-0.00027167887202381944","0.00022469582641684039"],["4.7815015451333e-05","-0.00024813351089834744"],["8.477069232449785e-05","0.0001610689206407264"],["-0.00011841504257155458","-5.287931105050551e-05"],["8.86098525274925e-05","-2.3011792943861106e-05"],["-3.844217334915886e-05","5.247878286442516e-05"],["-2.2482389058200155e-06","-4.676456278768065e-05"],["2.209496678649459e-05","2.5447644071006708e-05"],["-2.3542634908291515e-05","-4.589411102216869e-06"],["1.5059028766955561e-05","-7.847248915247397e-06"],["-4.838384133154465e-06","1.1124216411197158e-05"],["-2.2733803817027574e-06","-8.452676374804816e-06"],["5.024267074937024e-06","3.790683309101798e-06"],["-4.476865415485863e-06","7.006799512920609e-08"],["2.456933918839638e-06","-2.0190540211703407e-06"],["-4.6850503115629937e-07","2.233402034250017e-06"],["-7.325537705140137e-07","-1.4772148910481902e-06"],["1.065148788136211e-06","5.172809827026172e-07"],["-8.240365894126643e-07","1.75431005279358e-07"],["3.819374213070423e-07","-4.6332406821444776e-07"],["-7.391933654833347e-09","4.3238004899399663e-07"],["-1.880262261544635e-07","-2.4973286908490556e-07"],["2.1613955248455803e-07","5.9581313455003295e-08"],["-1.4744371723619187e-07","6.119430840226253e-08"],["5.538830812529667e-08","-9.9822205824851e-08"],["1.3303910146441373e-08","8.13335043422192e-08"],["-4.358463406088823e-08","-4.0551403596516186e-08"],["4.245949293672791e-08","3.961489692973385e-09"],["-2.558903050151415e-08","1.6402437519402023e-08"],["7.08409041537879e-09","-2.0567861963170347e-08"],["5.153299146111898e-09","1.4778174969303458e-08"],["-9.456083216054865e-09","-6.0982627775887395e-09"],["8.020400266878466e-09","-6.956123511228377e-10"],["-4.197957359107806e-09","3.862115714344016e-09"],["6.446527939062154e-10","-3.924448431234047e-09"],["1.3790000515780494e-09","2.390678945663569e-09"],["-1.8342552440334043e-09","-6.862197254112872e-10"],["1.3328353993669685e-09","-3.898167821188279e-10"],["-5.738323435346325e-10","7.049164684539188e-10"],["8.76805616041771e-12","-5.322349552269418e-10"],["2.306659940540813e-10","2.275397477068658e-10"],["-2.291504147599798e-10","-1.616906234272359e-11"],["1.3449752802043611e-10","-5.38001153877422e-11"],["-5.076587579646722e-11","4.044983990043615e-11"],["1.0173073166940004e-11","-1.2649252941631549e-11"]]},{"coeffs":[["0.03422596959824175","-0.022923997365053805"],["0.04145263676891797","0.5524018603756911"],["-0.22067365961047133","-0.0005309777217369188"],["-0.07216818232705986","0.9358230607505006"],["-1.6845754704671634","-0.06781856753489957"],["-0.022284497136450167","-1.7400119140781785"],["1.372248275580861","-0.0006479688075892055"],["-0.034164415895003984","0.8180733104095683"],["-0.28222192781050914","0.03581620196200123"],["-0.0669674489162291","0.11198109196078744"],["-0.25621674353422863","0.052683562658553076"],["-0.1689599608750533","-0.11292783613820925"],["-0.10496608657776949","-0.097606391225852"],["-0.07345835728177309","-0.1331813606602683"],["-0.0035960820594383457","-0.12067769065101835"],["0.01920458831700296","-0.08671004036268128"],["0.03722639402335997","-0.06585712099670656"],["0.04487645001666352","-0.035419236592812486"],["0.038780644969013366","-0.015360140558000201"],["0.03272679155036662","-0.0017306109983326265"],["0.023243871177540416","0.007656006358760508"],["0.014594005508607432","0.010777355076914345"],["0.008010635505745638","0.011561587636781832"],["0.002769249372583469","0.010241546450297245"],["-0.0003196831617084129","0.007951772165474788"],["-0.002057680840926712","0.005696774150744771"],["-0.002748323277192942","0.0035603506541980853"],["-0.0026958243401448774","0.0019249947996004396"],["-0.002323510530245559","0.0007636440623731117"],["-0.0017783350953520071","1.3123796219628442e-05"],["-0.0012359482009999766","-0.0003810855604538906"],["-0.000773373333150583","-0.0005465152321157264"],["-0.0004114136602133779","-0.0005561287747368523"],["-0.00016234421452962982","-0.00048210892875672417"],["-5.102955634438089e-06","-0.0003760779743429012"],["7.965612443998657e-05","-0.0002654551290832806"],["0.00011325302049017785","-0.00016976202759826447"],["0.00011570311448745893","-9.495542976353624e-05"],["0.0001005818721462266","-4.181166493384088e-05"],["7.856295009395299e-05","-7.930599086329785e-06"],["5.593678816046973e-05","1.1205817687340957e-05"],["3.6100655100009134e-05","1.9708831290539248e-05"],["2.061204076616323e-05","2.1436329709770563e-05"],["9.537989986311245e-06","1.935842478647862e-05"],["2.369256706427034e-06","1.553953971136769e-05"],["-1.7359664482022707e-06","1.136257547008983e-05"],["-3.6606659524731896e-06","7.5731757037569834e-06"],["-4.160197642539826e-06","4.521584486284697e-06"],["-3.845056780153748e-06","2.2875670171165234e-06"],["-3.1442719812025603e-06","7.930415496597889e-07"],["-2.3385676662056716e-06","-1.0239665071185426e-07"],["-1.5912200680146309e-06","-5.594443505145588e-07"],["-9.78092947963555e-07","-7.230729242272401e-07"],["-5.213116691940799e-07","-7.102985151861375e-07"],["-2.1008918961784054e-07","-6.076688976728608e-07"],["-1.842767557428292e-08","-4.7261578613591096e-07"],["8.390436436895447e-08","-3.3987572068126043e-07"],["1.254300238148553e-07","-2.2709393700771464e-07"],["1.2952505505254106e-07","-1.4048863342313634e-07"],["1.1372222129310938e-07","-7.949648616574266e-08"],["8.998396088132048e-08","-4.000746461643803e-08"],["6.563494118710806e-08","-1.6733856806605944e-08"],["4.454841433327069e-08","-4.5563035504103845e-09"],["2.8203637190473248e-08","7.652571660208382e-10"],["1.662333598445072e-08","2.3386361121945527e-09"],["9.072160698937496e-09","2.2037408546727776e-09"],["4.542152372835339e-09","1.5294834694900255e-09"],["2.058133025977518e-09","8.728147409608101e-10"],["8.271701121182543e-10","4.191888286754262e-10"],["2.858928829189836e-10","1.6757723447027203e-10"],["8.07835608746789e-11","5.361988437507375e-11"],["1.693591518311061e-11","1.2594968414443043e-11"],["2.0300000999804624e-12","1.6772674968558887e-12"]]}],"selected_derivative_coeffs":[[["-0.052687027399529976","0.05333649936451321"],["0.1361923157765967","-0.15315581427052236"],["-0.16232722840799463","0.22957876353575882"],["0.11931105466993773","-0.2610452703397244"],["-0.02887700188541844","0.22849206037750416"],["-0.05898213334641389","-0.13281712098860546"],["0.0933099543460915","0.009527381680968748"],["-0.06150499336237444","0.08317952810037704"],["-0.0006359025158151244","-0.1096182562321672"],["0.04967521191551309","0.08004287859290515"],["-0.06484861231517905","-0.027179307447913244"],["0.048867066919766604","-0.017707093555038175"],["-0.018596794378686398","0.0380940870565177"],["-0.008074662241330872","-0.03457164458978758"],["0.021249454158790062","0.0180357948759206"],["-0.020609838118617156","-0.0007075365579950953"],["0.011881861657117023","-0.009795590430827956"],["-0.0019438106952810081","0.011906769241825424"],["-0.004624947374479355","-0.00827406549148506"],["0.00655914066770727","0.0028369123722505455"],["-0.005045350133262378","0.0014045173931198922"],["0.0021758660821883115","-0.0032427861384679265"],["0.00030935393704386205","0.002981994867173037"],["-0.001584038566059124","-0.0016479340437480347"],["0.001672165938090442","0.0002486605989359499"],["-0.0010630236630687247","0.0006284504233513318"],["0.00030727251839294764","-0.000867093874298303"],["0.0002315219281612339","0.0006580005431542562"],["-0.0004384605701695521","-0.0002844959132622777"],["0.00038134997173774703","-3.239074142343308e-05"],["-0.00020147785019063614","0.0001937319559605496"],["2.4552599528803028e-05","-0.0002066341436516695"],["8.178517405822553e-05","0.000133308674355422"],["-0.00010818356219296836","-4.150276257910241e-05"],["8.072813649299139e-05","-2.4641504013586797e-05"],["-3.458958936478153e-05","5.111669660667249e-05"],["-3.847799204689715e-06","-4.575645326018464e-05"],["2.3243438927297107e-05","2.5184998387718213e-05"],["-2.4820774549078388e-05","-4.316952386116032e-06"],["1.613316425310521e-05","-8.654504752624597e-06"],["-5.233085687488828e-06","1.2349581199652946e-05"],["-2.6714520696510903e-06","-9.604490280113552e-06"],["5.9200805429113365e-06","4.435018133902198e-06"],["-5.407459700499591e-06","5.730635628365422e-08"],["3.0616195662528415e-06","-2.459923064747727e-06"],["-6.257884188051601e-07","2.814366886630889e-06"],["-9.262382190268185e-07","-1.929239117109427e-06"],["1.4086773212850956e-06","7.152790819797509e-07"],["-1.1309632618868813e-06","2.1141535267931584e-07"],["5.502883089534489e-07","-6.294205349724223e-07"],["-2.826781685327028e-08","6.142523691684331e-07"],["-2.6313051909700997e-07","-3.720389005580184e-07"],["3.1951364305384045e-07","1.0021162340667506e-07"],["-2.2815267788929585e-07","8.391695679869054e-08"],["9.224504730706437e-08","-1.508296849366746e-07"],["1.5795828530015755e-08","1.2937614199197825e-07"],["-6.767617075676701e-08","-6.870776949012737e-08"],["6.959425782935135e-08","1.0121576955774192e-08"],["-4.396015575272369e-08","2.5043531868239408e-08"],["1.3397139686858453e-08","-3.4291417035069675e-08"],["7.988760035937622e-09","2.6186800097945762e-08"],["-1.6126872316785986e-08","-1.1953813025388816e-08"],["1.400199299096163e-08","-6.307191645976312e-11"],["-7.309196852497892e-09","6.284089528882987e-09"],["9.725971506177722e-10","-7.0771655371521655e-09"],["2.522057805859518e-09","4.778024949388484e-09"],["-3.0864556689378853e-09","-1.8362204401099623e-09"],["1.9851862978798835e-09","-2.3968767968255e-10"],["-6.288834389456799e-10","1.0644449734778514e-09"],["-1.8072827319183607e-10","-9.91980443481627e-10"],["3.617261627168474e-10","5.812426868722322e-10"],["-2.2205728400789463e-10","-2.2476510639351486e-10"],["6.469383671764434e-11","4.742162137671719e-11"]],[["-0.0011895819759874474","-0.0018466689751143529"],["1.7896717120510065e-05","-0.00535307310068837"],["0.008087686320953235","-0.004431502464329856"],["0.014949644336259664","0.00811005927186671"],["0.003361447756053887","0.02727873227875291"],["-0.03121182395904734","0.027019695576555775"],["-0.059227928109220396","-0.017284916218004986"],["-0.03340200431198267","-0.09175861576395863"],["0.06394109620309511","-0.14285113332710808"],["0.1979737637267157","-0.12186410710371315"],["0.3095217854185964","-0.024155209303826232"],["0.3572342868930597","0.11542899222830394"],["0.33310590710103155","0.25216838190760266"],["0.25326118856553875","0.3526986045311043"],["0.14401372207700194","0.4008769890457064"],["0.03185635044396828","0.39628026356848123"],["-0.06288215048168212","0.3497016131088259"],["-0.12888564525075444","0.2773415198900159"],["-0.16343401080815553","0.19561875581630653"],["-0.1701141641365495","0.11780485039183444"],["-0.15601932524227735","0.05257890153364897"],["-0.12927174001078773","0.004031925544161953"],["-0.09726703345680121","-0.027459814519065935"],["-0.06570225832488645","-0.04400699244072573"],["-0.038269059916491856","-0.04900094936856218"],["-0.016807063851449727","-0.04614456638548835"],["-0.0017046873540010885","-0.03879999660600943"],["0.0076205470110751435","-0.029639306972671788"],["0.012275433914779891","-0.02053549276761481"],["0.013538325130958737","-0.012615343692609358"],["0.012618854235527888","-0.006400469176463396"],["0.010522449953722198","-0.0019790061489199824"],["0.007997834427190709","0.0008305269464007847"],["0.005541570401565364","0.002344393699362601"],["0.0034356415419056086","0.0029155655457049345"],["0.0017990019046388438","0.002871309177234563"],["0.0006399527287336843","0.0024804215673585894"],["-9.839010410067173e-05","0.0019422606665052155"],["-0.0005029893251734901","0.001389876188000192"],["-0.0006666248897406031","0.000900791050676587"],["-0.0006732075205651166","0.0005106602660083982"],["-0.0005905824867340217","0.0002266821354357968"],["-0.0004685835884965681","3.902519929207103e-05"],["-0.0003403323937542068","-7.043169223313377e-05"],["-0.00022519702816336656","-0.00012206752042431728"],["-0.0001322866812334422","-0.0001348307654351189"],["-6.377567065663998e-05","-0.00012436586532359048"],["-1.768423796150951e-05","-0.00010240846923241097"],["1.0018296362227883e-05","-7.697032157328706e-05"],["2.397068443546779e-05","-5.2938770048639525e-05"],["2.8537732209950916e-05","-3.282578973830758e-05"],["2.7357722116060167e-05","-1.7499095464849187e-05"],["2.3188246422173966e-05","-6.805089103249188e-06"],["1.7937597986380778e-05","-4.844412709234802e-08"],["1.279437384636004e-05","3.6716580353435916e-06"],["8.393957561243011e-06","5.249244530019797e-06"],["4.983238347601533e-06","5.455821294963705e-06"],["2.5626360057497206e-06","4.893146503409169e-06"],["9.970192265377548e-07","3.9899214371622765e-06"],["9.503529585130374e-08","3.0230459570031766e-06"],["-3.393077807500196e-07","2.1495616152973936e-06"],["-4.771649785046081e-07","1.4402516490994229e-06"],["-4.516368001611659e-07","9.097123278614485e-07"],["-3.5557288484003347e-07","5.404844492606665e-07"],["-2.460805022821162e-07","3.0066262994967423e-07"],["-1.5240243954003061e-07","1.5549209996601833e-07"],["-8.467913558606964e-08","7.400550960178998e-08"],["-4.1917445623838406e-08","3.195476185671384e-08"],["-1.8196378042033128e-08","1.2263258677835851e-08"],["-6.737551342805954e-09","4.054851039271491e-09"],["-2.0271868805167617e-09","1.0974884116409314e-09"],["-4.5165904490462386e-10","2.2073617681711033e-10"],["-5.76382346190623e-11","2.5443596667170785e-11"]]],"rows":[{"beta_rational":["41285324336488729/100000000000000000","2562144536446039/2000000000000000","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","-1/5","6055706029476737/10000000000000000","-1/5","-1/5","-1/5","-1/5","-1/5","9273929928037537/10000000000000000","1/5"],"shapes":[{"coeffs":[["-0.06236408227166013","0.0411717850105032"],["0.2814868794628077","0.3402580187837669"],["-0.49011178235632413","0.35235745951511294"],["0.09884074108927283","0.45286121248050665"],["-1.536854736049111","0.43703695516711366"],["-0.43135184405773824","-1.8958224112320496"],["1.6360108482823357","-0.11858794249018186"],["-0.30433239951642366","1.02046612665453"],["-0.3274113598738077","-0.46932331290407936"],["0.3051531150549114","0.1159507267100393"],["-0.22575415143920538","0.0537592382061221"],["0.1020528280303961","-0.14032842897232875"],["0.010437963767369492","0.1254477731874415"],["-0.06072541532335034","-0.06510489080954718"],["0.06147839735271752","0.010985363621341634"],["-0.03925940096482461","0.020033466253337656"],["0.013481585604717508","-0.028528483138214572"],["0.004745065016834998","0.02233189904254293"],["-0.01233022195735493","-0.010937668532060567"],["0.011725238020073855","0.001141988585168016"],["-0.007203446157933848","0.00427553900073046"],["0.0023165398742646883","-0.0055243383455586435"],["0.001015132208298527","0.004202990748314109"],["-0.0023700986764280552","-0.0020387310996580303"],["0.00223578009489782","0.00020906804236937277"],["-0.0013863091973795824","0.0008059524441068301"],["0.00046694439048451317","-0.0010485994779528072"],["0.00016878138037594554","0.000810500441102886"],["-0.0004387609598911276","-0.00040793199754703943"],["0.0004275482541659473","5.972730608017608e-05"],["-0.0002754191679366277","0.00014075097387041352"],["0.00010275124903016068","-0.00019640355239191224"],["2.1588231603983242e-05","0.00015834419925061282"],["-7.867254070516349e-05","-8.486301354451398e-05"],["8.163763384693668e-05","1.8029919910862318e-05"],["-5.561358894698565e-05","2.273081470497586e-05"],["2.33732667664813e-05","-3.622721013085896e-05"],["1.226476064349611e-06","3.1052915961069884e-05"],["-1.3597592713050216e-05","-1.794107851556168e-05"],["1.5476436045161843e-05","5.112633060206515e-06"],["-1.1280700490487002e-05","3.2715116209046923e-06"],["5.3324552604058746e-06","-6.5439209672199335e-06"],["-4.5811977075296506e-07","6.067298988858208e-06"],["-2.234053418441225e-06","-3.7998119552172676e-06"],["2.895374899790954e-06","1.3548912015535094e-06"],["-2.279766065745298e-06","3.7009168361435317e-07"],["1.2031893178317451e-06","-1.1476856260333386e-06"],["-2.429848670612128e-07","1.1738016033862486e-06"],["-3.3885357834886635e-07","-7.993670434423524e-07"],["5.310133159422066e-07","3.3970356645771e-07"],["-4.5633798010553337e-07","1.2678142569062691e-08"],["2.6694001129312377e-07","-1.9279948157801912e-07"],["-7.999612556555025e-08","2.235614247958273e-07"],["-4.41433477719856e-08","-1.6612630621392695e-07"],["9.463452906241373e-08","8.147233429013069e-08"],["-9.003244140076516e-08","-1.041679072322477e-08"],["5.813727918252985e-08","-3.01760441317738e-08"],["-2.2437961510229304e-08","4.1506492506158467e-08"],["-3.5517879716189886e-09","-3.383100272516827e-08"],["1.597553249501109e-08","1.8773569432601823e-08"],["-1.729010078753766e-08","-4.843432376961189e-09"],["1.2432535170957864e-08","-3.898051021200308e-09"],["-5.990925574053777e-09","7.073561847810538e-09"],["8.390523434947544e-10","-6.363408405943097e-09"],["2.0008023246811213e-09","3.952940196664556e-09"],["-2.7981439538025733e-09","-1.5350763514363095e-09"],["2.3766871346503778e-09","-4.8997645209683205e-11"],["-1.5410436300821718e-09","6.957254344899857e-10"],["7.964193227281979e-10","-7.062893424142086e-10"],["-3.2464739546106017e-10","4.589167921622082e-10"],["9.901703956528549e-11","-2.1352243064583576e-10"],["-1.990050614043753e-11","6.809832023832183e-11"],["1.8228984789123924e-12","-1.1871554634722962e-11"]]},{"coeffs":[["0.03323088502523976","-0.024171788035086385"],["0.04126543895745256","0.548597808525578"],["-0.21463595048040532","-0.003579926745294097"],["-0.06111589304622283","0.9431201690556896"],["-1.6843079497066689","-0.044654138239709644"],["-0.052690655124092114","-1.7176803511913032"],["1.3156650480847871","-0.016167629257726385"],["-0.07510237944093957","0.7409409211266289"],["-0.25645043722719846","-0.08211959962356138"],["0.04264553607357651","0.008468925190513532"],["-0.09180306381518573","0.01244591630529155"],["-0.000178898130003739","-0.07581162157968564"],["0.026928331262594717","-0.0012508840826865389"],["0.0029216618264735613","-0.00957293916958145"],["0.019064899680488027","0.00030310519804887284"],["0.0020799095211662478","0.011939018167382917"],["-0.0020645480908650085","0.0024107155958095227"],["-0.0012364767699038432","0.0035215636927333257"],["-0.00379059427899391","0.00039627356780615777"],["-0.0010573507815642908","-0.0014851437918428736"],["-0.0004058691494534234","-0.0006803528345595115"],["8.441600552736635e-05","-0.0009629645395020597"],["0.0006146630934711591","-0.0002797606126836602"],["0.0002951783702885609","5.623267125985619e-05"],["0.000225912998315424","9.87964238480138e-05"],["5.8383256826330005e-05","0.00019611589254779282"],["-5.904562115619456e-05","9.271951776942948e-05"],["-5.2356508746836154e-05","3.996235412239707e-05"],["-5.925243535076964e-05","2.4013006718179134e-06"],["-2.747162020357468e-05","-2.7184832429821033e-05"],["-4.944246029400195e-06","-1.9999445511301667e-05"],["3.7948739791672526e-06","-1.5361885965311756e-05"],["1.0185922987133278e-05","-6.104069762818348e-06"],["6.985534412761143e-06","9.703816216391537e-07"],["3.9311506987973335e-06","2.5758668846680357e-06"],["1.1914293121950293e-06","3.3291344798783302e-06"],["-8.604024114536705e-07","2.0366953649693064e-06"],["-1.1263377358179457e-06","7.916605809265337e-07"],["-1.0421420909251168e-06","4.7250120311925324e-08"],["-5.782114924200696e-07","-4.3076596788881636e-07"],["-1.427544940177153e-07","-4.1284119709052727e-07"],["6.363789652324176e-08","-2.902757193071397e-07"],["1.66433054040068e-07","-1.319829313468321e-07"],["1.3867548346739545e-07","-1.5499527939974204e-09"],["8.007689578508939e-08","4.633095346745844e-08"],["2.845991434750445e-08","5.85157617019388e-08"],["-8.999079172066988e-09","4.1265632766603776e-08"],["-1.99672448107334e-08","1.84534079814385e-08"],["-1.9098455029885244e-08","2.935598228280327e-09"],["-1.1929190938792895e-08","-6.2085441866578404e-09"],["-4.1304586479879165e-09","-7.61686344591103e-09"],["4.5035341426422513e-10","-5.721142231274716e-09"],["2.609267236045935e-09","-2.9437460632563414e-09"],["2.5883725903859517e-09","-5.230375679939379e-10"],["1.6666784929310884e-09","6.595437482307776e-10"],["7.088669400269021e-10","1.0104113340223886e-09"],["-9.280901028853728e-12","8.106311853938662e-10"],["-3.1075698173098675e-10","4.2677135925787105e-10"],["-3.4505920535361353e-10","1.1719605427512216e-10"],["-2.425631839856543e-10","-7.248420235102495e-11"],["-1.0748751925882894e-10","-1.2959371082807673e-10"],["-1.2447007556731658e-11","-1.1042747206804374e-10"],["3.653633768579733e-11","-6.464141572602651e-11"],["4.5548507330683284e-11","-2.0493735144231457e-11"],["3.3490904246825e-11","5.3694939440647305e-12"],["1.696811381913958e-11","1.5012166966124012e-11"],["3.5014222749650277e-12","1.3840000404157265e-11"],["-3.3623180576373596e-12","8.42633835699313e-12"],["-5.101855955168105e-12","3.5226970610721266e-12"],["-4.110548452294636e-12","5.016623805142075e-13"],["-2.2774738186247984e-12","-4.653462852871069e-13"],["-9.419357388815204e-13","-4.656859068344407e-13"],["-2.358480171135982e-13","-2.0273590051754297e-13"]]}]}]},"CURRENT_WALL_CERTIFICATE_beta3_records":[{"mode":"endpoint","side":"plus","K":{"lo_num":"4221842037645295358904049373334369745845234946230307086497707632763761291154858036","hi_num":"4232837894787134897113582436788900223713543483663051771356611656285199652427056214","denominator_power_two":256,"display_lo":36460.53945008816,"display_hi":36555.50152577282},"sup_value":{"lo_num":"0","hi_num":"20994215273925186737221507579803525389880882749214658710132139728513","denominator_power_two":256,"display_lo":0.0,"display_hi":1.813095817875562e-10},"sup_dmu":{"lo_num":"0","hi_num":"31230650906592778884671606570453227444072212029280953779524503443257396","denominator_power_two":256,"display_lo":0.0,"display_hi":2.697131653146484e-07},"tail_value":{"lo_num":"523123463897789488304130312475750772211948058930584217327605907","hi_num":"524485947577963508509882124036222651893402829903768973282528454","denominator_power_two":256,"display_lo":4.517782409346173e-15,"display_hi":4.529549048061722e-15},"tail_dmu":{"lo_num":"5662886228616985180819111222594641502161796587646278521745237898017","hi_num":"5677635309095394688692118261566972524267784691255428245636696582626","denominator_power_two":256,"display_lo":4.890563997865938e-11,"display_hi":4.9033015523703575e-11},"elapsed_seconds":761.3568696975708},{"mode":"endpoint","side":"minus","K":{"lo_num":"23366056788853411739470804043571349825374350145333251767501247497727860524848791857","hi_num":"23377052646040851443174973240829593590173477673447100292862584796928595744738882146","denominator_power_two":256,"display_lo":201793.2048964469,"display_hi":201888.1669725254},"sup_value":{"lo_num":"0","hi_num":"25524525538651023709923169698107573258670782376730938887251962582","denominator_power_two":256,"display_lo":0.0,"display_hi":2.2043410484060306e-13},"sup_dmu":{"lo_num":"0","hi_num":"63282331833236317238907219549451299434602957120415861048203799832715","denominator_power_two":256,"display_lo":0.0,"display_hi":5.465168842712476e-10},"tail_value":{"lo_num":"2895260518045090122720322242117741992402373747265238595766949890","hi_num":"2896623001730914405611214971753503936368061793677811048164196854","denominator_power_two":256,"display_lo":2.5003957844747458e-14,"display_hi":2.5015724483511804e-14},"tail_dmu":{"lo_num":"31341608716483535591322162602673431030897467581824388547548056423587","hi_num":"31356357797023109999942203671370502040318035782532829997955740109804","denominator_power_two":256,"display_lo":2.706714156633691e-10,"display_hi":2.707987912089415e-10},"elapsed_seconds":926.8012044429779}]}
```


# Exact output: GEOMETRY_AUDIT.json

```json
{
  "scope": "Exact two-pole lower witnesses for BOTH directed widths; necessary tests only, no upper spectral conclusion",
  "records": [
    {
      "source": "DEPARTURE_RESPONSE.json",
      "current_beta": [
        "-8714675663511271/100000000000000000",
        "2562144536446039/2000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "6055706029476737/10000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "9273929928037537/10000000000000000",
        "9/5"
      ],
      "departure": [
        "1/2",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "-8/5"
      ],
      "endpoint_beta": [
        "41285324336488729/100000000000000000",
        "2562144536446039/2000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "6055706029476737/10000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "9273929928037537/10000000000000000",
        "1/5"
      ],
      "positive_axis_width": "18/5",
      "negative_axis_width": "338714675663511271/100000000000000000",
      "additional_max_material_cost": "8/5",
      "checks": {
        "current_and_endpoint_in_box": true,
        "positive_axis_width_gt_22_over_7": true,
        "negative_axis_width_gt_22_over_7": true,
        "material_speed_is_8_over_5": true
      }
    },
    {
      "source": "REPAIR_RESPONSE.json",
      "current_beta": [
        "-8714675663511271/100000000000000000",
        "2562144536446039/2000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "6055706029476737/10000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "9273929928037537/10000000000000000",
        "9/5"
      ],
      "departure": [
        "7/10",
        "2/5",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "0",
        "-8/5"
      ],
      "endpoint_beta": [
        "61285324336488729/100000000000000000",
        "3362144536446039/2000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "6055706029476737/10000000000000000",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "-1/5",
        "9273929928037537/10000000000000000",
        "1/5"
      ],
      "positive_axis_width": "18/5",
      "negative_axis_width": "318714675663511271/100000000000000000",
      "additional_max_material_cost": "8/5",
      "checks": {
        "current_and_endpoint_in_box": true,
        "positive_axis_width_gt_22_over_7": true,
        "negative_axis_width_gt_22_over_7": true,
        "material_speed_is_8_over_5": true
      }
    }
  ],
  "identity_checks": {
    "beta3_exactly_frozen": true,
    "beta3_base_trials_exactly_frozen": true,
    "initial_and_repair_minus_endpoint_identical_geometry": true,
    "initial_and_repair_minus_endpoint_identical_trials": true
  }
}
```


# Exact output: REPAIR_WALL_CERTIFICATE.json

```json
{
  "scope": "outward integer rational Taylor jets whole meridian incl poles and complex Cauchy tails",
  "records": [
    {
      "mode": "derivative",
      "side": "plus",
      "K": {
        "lo_num": "29117939874663869839743829568198861842708552787076410371392013415717930674889562645",
        "hi_num": "29242813401381423106015150640801711518785724947053769223911712031760109007981244746",
        "denominator_power_two": 256,
        "display_lo": 251467.4367347028,
        "display_hi": 252545.86555950466
      },
      "sup_value": {
        "lo_num": "0",
        "hi_num": "132131831768585120442995875945346707393164533195212146913791175753233",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.141112770646884e-09
      },
      "sup_dmu": {
        "lo_num": "0",
        "hi_num": "196979776826008505826723877493339351122618068630032982678658821618881814",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.7011505546142961e-06
      },
      "tail_value": {
        "lo_num": "3607969562332898784969974310384266531907784713331023063596717432",
        "hi_num": "3623442493641824262996097839773962715965612615550180679302612533",
        "denominator_power_two": 256,
        "display_lo": 3.1159033281957246e-14,
        "display_hi": 3.129266012478252e-14
      },
      "tail_dmu": {
        "lo_num": "39056785936476819761412110477668311531692042062481657666729265740048",
        "hi_num": "39224282628314696478970329986673114109287180222275784450690681033038",
        "denominator_power_two": 256,
        "display_lo": 3.3730098656765606e-10,
        "display_hi": 3.3874751623078865e-10
      },
      "elapsed_seconds": 260.96450448036194
    },
    {
      "mode": "derivative",
      "side": "minus",
      "K": {
        "lo_num": "578813509014200885738671756647259475520256304293126316908259703650720372449930731919",
        "hi_num": "579084796686016321569039880606013129783184404250795436809636614581566268622877181965",
        "denominator_power_two": 256,
        "display_lo": 4998731.025812317,
        "display_hi": 5001073.911873034
      },
      "sup_value": {
        "lo_num": "0",
        "hi_num": "536820640250297175838658783059447892496889552819266485297000686247",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 4.636073533055284e-12
      },
      "sup_dmu": {
        "lo_num": "0",
        "hi_num": "1452201862189189662299009787220674492613440075144169839362655333715094",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 1.2541460057887877e-08
      },
      "tail_value": {
        "lo_num": "71720098735674823343085602716386481750727442116000959218083461677",
        "hi_num": "71753713670892061066282139440264042543950829635204236817537492351",
        "denominator_power_two": 256,
        "display_lo": 6.193868614693037e-13,
        "display_hi": 6.196771657158084e-13
      },
      "tail_dmu": {
        "lo_num": "776380314542070773377950661633843148734731807683155526529927484589161",
        "hi_num": "776744201017930974194085056889349726830059723776748035583674431473300",
        "denominator_power_two": 256,
        "display_lo": 6.704951259242566e-09,
        "display_hi": 6.708093844183014e-09
      },
      "elapsed_seconds": 520.7485599517822
    },
    {
      "mode": "endpoint",
      "side": "plus",
      "K": {
        "lo_num": "113812534027823871372108271519709509251585944011865525812693313367387620418378567462",
        "hi_num": "113823529886089277338163467951118187184692445148657447501531143756378636335422138775",
        "denominator_power_two": 256,
        "display_lo": 982904.227546709,
        "display_hi": 982999.189632097
      },
      "sup_value": {
        "lo_num": "0",
        "hi_num": "82444099123328269578301040197881117236002896705848535809333970919351",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 7.120011364019771e-10
      },
      "sup_dmu": {
        "lo_num": "0",
        "hi_num": "103932863174523289082065704417429841084916662436015686233371725956286466",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 8.975817247887514e-07
      },
      "tail_value": {
        "lo_num": "14102376759891090250425257060074497928337208214177857757050853979",
        "hi_num": "14103739243710484060574099841570707661394836556908391218318906214",
        "denominator_power_two": 256,
        "display_lo": 1.217905027258661e-13,
        "display_hi": 1.2180226936578398e-13
      },
      "tail_dmu": {
        "lo_num": "152660243051072464973746325569172165002525755662505907056897930169057",
        "hi_num": "152674992133057948596294712799265991964265019276612893279904776740008",
        "denominator_power_two": 256,
        "display_lo": 1.3183995906507473e-09,
        "display_hi": 1.3185269662088068e-09
      },
      "elapsed_seconds": 678.9600698947906
    },
    {
      "mode": "endpoint",
      "side": "minus",
      "K": {
        "lo_num": "873388085951980669422394128294982750259332683501070049134059976916945324113714909",
        "hi_num": "884383943095626524184866178597800755782634783846028241572490735038623313877768723",
        "denominator_power_two": 256,
        "display_lo": 7542.726724292619,
        "display_hi": 7637.688799992884
      },
      "sup_value": {
        "lo_num": "0",
        "hi_num": "68215182297406568767832491330019212663140792082086036058438806347",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 5.891178123368979e-13
      },
      "sup_dmu": {
        "lo_num": "0",
        "hi_num": "88744513972388335514033617439484382012215009394509795671535455187280",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 7.664125810054798e-10
      },
      "tail_value": {
        "lo_num": "108220486881382162037570584332697962340743504143338391525155428",
        "hi_num": "109582970561780000795424450432605922928248846697490108003977164",
        "denominator_power_two": 256,
        "display_lo": 9.346103658220035e-16,
        "display_hi": 9.463770045394847e-16
      },
      "tail_dmu": {
        "lo_num": "1171502230560516387222706942627788684904597109995087136601453977166",
        "hi_num": "1186251311041348762896297593711592345115854943907001489158481931728",
        "denominator_power_two": 256,
        "display_lo": 1.0117290725789733e-11,
        "display_hi": 1.0244666270854855e-11
      },
      "elapsed_seconds": 851.391679763794
    }
  ]
}
```


# Exact output: INITIAL_ENDPOINT_PLUS_CERTIFICATE.json

```json
{
  "scope": "outward integer rational Taylor jets whole meridian incl poles and complex Cauchy tails",
  "records": [
    {
      "mode": "endpoint",
      "side": "plus",
      "K": {
        "lo_num": "6933539298442594388836085955913283082387469953729720045148091985544698893972749837",
        "hi_num": "6944535155584501139844112169946226000126320473954807453841207415571639051561908094",
        "denominator_power_two": 256,
        "display_lo": 59879.21406472153,
        "display_hi": 59974.17614040677
      },
      "sup_value": {
        "lo_num": "0",
        "hi_num": "3930327051648225602888717747378558634293199551658471585311132966367",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 3.3942966894681466e-11
      },
      "sup_dmu": {
        "lo_num": "0",
        "hi_num": "4864040636465850145156102755708291636059575897297977942372206249302565",
        "denominator_power_two": 256,
        "display_lo": 0.0,
        "display_hi": 4.2006674795347945e-08
      },
      "tail_value": {
        "lo_num": "859126670901152128737131440381545783241434986759441287518555133",
        "hi_num": "860489154581334477201414121004409468370605529363269787998674550",
        "denominator_power_two": 256,
        "display_lo": 7.419562740079503e-15,
        "display_hi": 7.431329378795124e-15
      },
      "tail_dmu": {
        "lo_num": "9300168944886529101026410289478859038700425365240489000429433406304",
        "hi_num": "9314918025365028763487765204747161696464429227575875922198223237608",
        "denominator_power_two": 256,
        "display_lo": 8.031782659889492e-11,
        "display_hi": 8.04452021439399e-11
      },
      "elapsed_seconds": 155.36909890174866
    }
  ]
}
```


# Exact output: REPAIR_NORM_CERTIFICATE.json

```json
{
  "scope": "all-angle norms and real pairing of exact rational finite trial fields only; actual response controlled by separate whole-wall estimates",
  "current_norm": {
    "lo_num": "1732660229128911898160230953167041668952087584309241252571267988110666517132672",
    "hi_num": "1732660229128911898160230953167041668952087584309249867353213820385470536515000",
    "denominator_power_two": 256,
    "display_lo": 14.963545787465845,
    "display_hi": 14.963545787465845
  },
  "derivative_trial_norm": {
    "lo_num": "959638871154875144865189005707638649347805536531524653198918824571371348688881",
    "hi_num": "959638871154875144865189005707638649347805536531534224904775042457270139073454",
    "denominator_power_two": 256,
    "display_lo": 8.287603043314062,
    "display_hi": 8.287603043314062
  },
  "linear_trial_norm": {
    "lo_num": "1915994122329302995565918032163803242756548944350337000319547101638888608148661",
    "hi_num": "1915994122329302995565918032163803242756548944350356395894665820184022256757830",
    "denominator_power_two": 256,
    "display_lo": 16.546848191006106,
    "display_hi": 16.546848191006106
  },
  "selected_half_J_slope_trial": {
    "lo_num": "-1088091412357095561188701456884934240370245126965306366325151034399053611509252",
    "hi_num": "-1088091412357095561188701456884934240370245126964777196505405149689122195881802",
    "denominator_power_two": 256,
    "display_lo": -9.396940840466652,
    "display_hi": -9.396940840466652
  },
  "endpoint_trial_norm": {
    "lo_num": "1792138810959950800723147548268175420234498282130093828585496457515069436948406",
    "hi_num": "1792138810959950800723147548268175420234498282130104193210956236480697507433522",
    "denominator_power_two": 256,
    "display_lo": 15.477212845576675,
    "display_hi": 15.477212845576675
  },
  "endpoint_linear_remainder_trial_norm": {
    "lo_num": "482142390433892842061905677660687809374061693663014746933784471122566987033603",
    "hi_num": "482142390433892842061905677660687809374061693663043858910364048351414872756241",
    "denominator_power_two": 256,
    "display_lo": 4.163862951343254,
    "display_hi": 4.163862951343254
  }
}
```


# Exact output: INITIAL_NORM_CERTIFICATE.json

```json
{
  "scope": "all-angle norms and real pairing of exact rational finite trial fields only; actual response controlled by separate whole-wall estimates",
  "current_norm": {
    "lo_num": "1732660229128911898160230953167041668952087584309241252571267988110666517132672",
    "hi_num": "1732660229128911898160230953167041668952087584309249867353213820385470536515000",
    "denominator_power_two": 256,
    "display_lo": 14.963545787465845,
    "display_hi": 14.963545787465845
  },
  "derivative_trial_norm": {
    "lo_num": "548407980715046907427026179740058669437728695854880440949001093318444045958224",
    "hi_num": "548407980715046907427026179740058669437728695854892394442722813371065001538503",
    "denominator_power_two": 256,
    "display_lo": 4.736143758414129,
    "display_hi": 4.736143758414129
  },
  "linear_trial_norm": {
    "lo_num": "1786536750657711327052924814559245941227109710893694786506350357219669679443277",
    "hi_num": "1786536750657711327052924814559245941227109710893713307951519606088094811156882",
    "denominator_power_two": 256,
    "display_lo": 15.42883250855073,
    "display_hi": 15.42883250855073
  },
  "selected_half_J_slope_trial": {
    "lo_num": "-479951705675655874839397717057889650498152856606351948608852287145632837056801",
    "hi_num": "-479951705675655874839397717057889650498152856605880663184742778062825138261423",
    "denominator_power_two": 256,
    "display_lo": -4.144943828520043,
    "display_hi": -4.144943828520043
  },
  "endpoint_trial_norm": {
    "lo_num": "1760124258606340558744595342162797639858243058751787478640251967328953694369864",
    "hi_num": "1760124258606340558744595342162797639858243058751796483694098204645998802170543",
    "denominator_power_two": 256,
    "display_lo": 15.200729775235,
    "display_hi": 15.200729775235
  },
  "endpoint_linear_remainder_trial_norm": {
    "lo_num": "178689430371159645370091931634824394750637237144029347168857303516956600966189",
    "hi_num": "178689430371159645370091931634824394750637237144082338364252305969181938157131",
    "denominator_power_two": 256,
    "display_lo": 1.5431920396991472,
    "display_hi": 1.5431920396991472
  }
}
```


# Exact output: ACTUAL_REPAIR_BOUNDS.json

```json
{
  "scope": "Complete actual physical repair departure via whole-wall certificates plus exact all-angle integrals and proved PDE error bounds. Not zero or global obstruction.",
  "errors": {
    "current": {
      "lo_num": "0",
      "hi_num": "22186088327424286339300751775496678021962522056834365581620626336590362624",
      "denominator_power_two": 256,
      "display_lo": 0.0,
      "display_hi": 0.00019160279837384953
    },
    "derivative": {
      "lo_num": "0",
      "hi_num": "281115765435382536744864884540117687712251554513317538357170725615454068736",
      "denominator_power_two": 256,
      "display_lo": 0.0,
      "display_hi": 0.0024277631337943566
    },
    "endpoint": {
      "lo_num": "0",
      "hi_num": "73798747179409341856120222894056518661883508851039827781382382265649643008",
      "denominator_power_two": 256,
      "display_lo": 0.0,
      "display_hi": 0.0006373384197961798
    },
    "half_J_pairing": {
      "lo_num": "0",
      "hi_num": "4390411983379775318802103720491724191201129262138004254267883703982308329619",
      "denominator_power_two": 256,
      "display_lo": 0.0,
      "display_hi": 0.03791633791477425
    }
  },
  "actual": {
    "current_norm": {
      "lo_num": "1732638043040584473873891652415266172274065621787184418205686367484329926770048",
      "hi_num": "1732682415217239322446570253918817165630109546831306701718795441011807126877624",
      "denominator_power_two": 256,
      "display_lo": 14.963354184667471,
      "display_hi": 14.963737390264217
    },
    "derivative_norm": {
      "lo_num": "959357755389439762328444140823098531660093284977011335660561653845755894620145",
      "hi_num": "959919986920310527401933870592178767035517788086047542443132213182885593142190",
      "denominator_power_two": 256,
      "display_lo": 8.285175280180267,
      "display_hi": 8.290030806447856
    },
    "J_prime": {
      "lo_num": "-2184963648680950673015007121210851929122892512454888741158837836206071839677742",
      "hi_num": "-2167402000747431571739798706328885032358087995405278384502274531970279775104366",
      "denominator_power_two": 256,
      "display_lo": -18.869714356762852,
      "display_hi": -18.718049005103754
    },
    "linear_norm": {
      "lo_num": "1915690820475540188742833866527487628390814730273766848415608310286936563717301",
      "hi_num": "1916297424183065802389002197800118857122283158426926547798604611535974301189190",
      "denominator_power_two": 256,
      "display_lo": 16.544228825073937,
      "display_hi": 16.549467556938275
    },
    "endpoint_norm": {
      "lo_num": "1792065012212771391381291428045281363715836398621242788757715075132803787305398",
      "hi_num": "1792212609707130210065003668491069476753160165638955233038737618862963157076530",
      "denominator_power_two": 256,
      "display_lo": 15.476575507156879,
      "display_hi": 15.47785018399647
    },
    "nonlinear_remainder_norm": {
      "lo_num": "481765289832950625896965391801478138489665596077593555202064297388349292959235",
      "hi_num": "482519491034835058226845963519897480258457791248465050642084222085632566830609",
      "denominator_power_two": 256,
      "display_lo": 4.160606246991289,
      "display_hi": 4.167119655695219
    },
    "norm_increase": {
      "lo_num": "59382596995532068934721174126464198085726851789936087038919634120996660427774",
      "hi_num": "59574566666545736191112016075803304479094543851770814833051251378633230306482",
      "denominator_power_two": 256,
      "display_lo": 0.5128381168926599,
      "display_hi": 0.5144959993289999
    },
    "J_increase": {
      "lo_num": "1807624833205454089589493630728162658482044137115459708817415966012966006350392",
      "hi_num": "1813521559070913267396031652003524507506359653019441179555878621524146979639543",
      "denominator_power_two": 256,
      "display_lo": 15.610952743936783,
      "display_hi": 15.661877862434073
    }
  },
  "checks": {
    "current_norm_14_95_to_14_98": true,
    "actual_initial_descent_Jprime_minus19_to_minus18_5": true,
    "actual_failed_endpoint_15_4_to_15_55": true,
    "actual_remainder_4_1_to_4_25": true,
    "actual_norm_increase_gt_0_4": true,
    "actual_J_increase_gt12": true
  },
  "initial_failed_departure": {
    "endpoint_error": {
      "lo_num": "0",
      "hi_num": "3514069059368693864000084296055903881416659989670794043849399769703520768",
      "denominator_power_two": 256,
      "display_lo": 0.0,
      "display_hi": 3.0348092710950226e-05
    },
    "actual_norm": {
      "lo_num": "1760120744537281190050731342078501583954361642091797807846208117929183990849096",
      "hi_num": "1760127772675399927438459342247093695762124475411786154488142054045768505691311",
      "denominator_power_two": 256,
      "display_lo": 15.20069942714229,
      "display_hi": 15.200760123327711
    },
    "actual_increase": {
      "lo_num": "27438329320041867604161088159684418324252095260491106127412676917376863971472",
      "hi_num": "27489729634815453564567689831827523488058853624601736282455686561438578921263",
      "denominator_power_two": 256,
      "display_lo": 0.23696203687807152,
      "display_hi": 0.23740593866024112
    },
    "check_actual_norm_gt15_1": true,
    "check_actual_increase_gt_0_1": true
  }
}
```


# Final scoped theorem and conclusion

# Exact scoped statement: two finite departures beyond both width tests

RH_MODE=RETHLAS_ONLY. This is a scoped physical calculation and theorem, not the original all-obstacle uniqueness/counterpair alternative.

Set k=1,d=e3 and use the same coefficient-one incident plane wave p(x)=exp(ix3). Put c±=±2e3 and B_j(mu)=binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j). Every written decimal below is an exact rational.

beta3+=[−.08714675663511271,1.2810722682230195,−.2,−.2,−.2,−.2,−.2,−.2,−.2];

beta3−=[−.2,.6055706029476737,−.2,−.2,−.2,−.2,−.2,.9273929928037537,1.8].

The first direction a has a+0=1/2 and a−8=−8/5, all other entries zero. The sole repair b has b+0=7/10,b+1=2/5,b−8=−8/5, all other entries zero. For v=a or b and 0≤t≤1, D±,v(t) is the radial solid about c± with radius6+sum_j(beta3±,j+t v±,j)B_j(omega3). Let f±,v(t) be the actual outgoing sound-soft far field, normalized by u^s(x)=exp(i|x|)f(x/|x|)/|x|+O(|x|^-2), and Delta_v(t)=f+,v(t)−f−,v(t) in L2(S2,dS). Both paths have the same Delta0 at t=0. Set J(t)=||Delta_b(t)||².

Both entire paths remain in the coefficient box[−1/5,9/5]^18. They consist of distinct real-analytic one-sided solids, strictly star-shaped about0, with connected own and common exteriors, support in B10, common inner core closed B_(7/2), union containing closed B5, and reach>3/20. The fixed balls closed B_(1/4)(±(15/2)e3) have respective own clearance≥1/20 and opposite clearance≥29/20.

At both endpoints the positive-axis directed origin-radial defect is18/5>pi. The opposite negative-axis defects are338714675663511271/10^17>pi for a and318714675663511271/10^17>pi for b. Thus both full directed radial widths exceed pi. Each additional maximum-material-speed integral is exactly8/5.

For the COMPLETE actual fields, the exact certificates prove

14.95<||Delta0||<14.98;

||Delta_a(1)||>15.1 and ||Delta_a(1)||−||Delta0||>0.1;

−19<J'(0)<−18.5;

15.4<||Delta_b(1)||<15.55;

||Delta_b(1)||−||Delta0||>0.4 and J(1)−J(0)>12;

4.1<||Delta_b(1)−Delta0−Delta_b'(0)||<4.25.

Consequently J has a minimum at an interior point of(0,1), and J''(t)>30 at some t in(0,1). These are statements along the specified real physical path, not stationarity or curvature claims in every shape direction. Neither endpoint is an equal-far-field pair. Passing the two width tests is not asserted sufficient for a resonant eigenspace or full physical matching.

The full preceding proof, finite rational code and exact interval outputs prove this statement only. No original equal-data counterpair or all-class uniqueness theorem is asserted.
