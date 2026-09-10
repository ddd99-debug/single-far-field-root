# Independent ordered audit: complete tail and actual-source sections

Run: `20260910T150302Z_26a35c4e7c4b`.
RH_MODE: `AUDIT_RH`. Requested model policy: `gpt-6-astra / ultra`; effective backend identity remains unverified.
Visibility: only the current submitted `prompt.md`, the three local verification skills, and fresh reasoning generated in this audit. No historical run, previous verdict, other workspace, source execution, installation, Git mutation, or canonical-state mutation was used.

This is a bounded sub-audit for the root verifier, not a global verdict. The audited input is TAIL_COMPLETE_PROOF (lines 2165–2721), TAIL_COMPLETE_METHOD (2728–2862), ACTUAL_SOURCE_COMPLETE_PROOF (2869–3468), and ACTUAL_SOURCE_COMPLETE_METHOD (3475–3628). The first part of the packet was read solely to extract the frozen problem, the submission scope, and its normalization. The M02 exact head certificate, source-byte binding, scalar S1–S3 bridge, and older/generic dependencies remain for the root's independent reconstruction.

No critical mathematical error or unsupported asserted implication was identified in these four sections, conditional on those explicitly identified upstream dependencies. This statement does not assert verification of the certificate, external retrieval, or the original obstacle problem. The openly unresolved signed-sum lower bound is an acknowledged limitation and was not classified as a proof gap in a theorem that does not claim it.

## Frozen assumptions and scope

The physical problem fixes real k>0, a direction d, a coefficient-one plane wave, all complex far-field data, and the full smooth admissible-obstacle class. These sections consistently study one auxiliary first variation on the two shells r=a,b, where a,b are consecutive positive roots of j1. They do not assert that these spheres are a physical counterexample pair, that a nonlinear family exists, that QTAIL or QTAIL4 is decided, or that the original alternatives A/B are resolved.

The mathematical objects checked here are the actual M02 field u+v exp(2i phi), its outgoing coefficients X_l, the exact commutator B=v_r-u_r*, the actual quadratic source g/rho=(E*B-EB*)/(i A), and the actual high-degree two-wall mismatch dgamma_l=g_b,l-Q_l g_a,l. The real-radial comparison x0 is always a comparison to that actual field, and is never substituted for it.

## TAIL_COMPLETE_PROOF, in textual order

### Definitions (2180–2219)

The normalization B_l=(2l-1)!!, alpha=a/b, c=alpha^2, beta=b^2/a, C_a=b/[2a(1-c)] is internally consistent. The c_l scattering coefficients are not confused with the scalar c. The functions E_r and X_l use the same order-two Legendre convention rho^2 P_l'' throughout.

### Lemma 1 (2220–2311): input reconstruction

1. The Legendre identity rho^2 P_l''=-l(l-1)P_l+2 sum_(j<=l-2,parity)(2j+1)P_j follows from the Legendre ODE and the derivative expansion. It includes the constant and linear coefficients. Thus projecting the two wall relations gives the displayed tail equation (5) with the stated kappa_j.
2. The incident coefficient (2j+1)i^j j_j(r) has the correct plane-wave normalization. Direct substitution h=j+iy gives j_j(b)-conj(q_j)j_j(a)=delta_j h_j(a)/2, so the factor 1/2 and phase in G_j are consistent.
3. The two same-parity differences have the stated recurrence signs. Conversely, with Y_j=p_j x_j+t_j x_(j+2)+f_j, the recurrence at degree j+2 gives Y_j-Y_(j+2)=x_(j+2), including j=0,1. Decay permits summing the tail and kills the parity constants; no omitted integration constant was found.
4. The positive polynomial for |h_l|^2 is normalized correctly. Its coefficient recurrence has C_0=1 and C_l=B_l^2. Descending coefficient comparison supplies the displayed upper/lower bounds, and the j-series bound has the correct argument r^2/[2(2l+3)].
5. For j>=128, alpha^2 exp(b^2/(j+3)+a^2/(j+1)) is bounded by (9/25)exp(2/3)<18/25<3/4. This justifies the q ratio margin. Reverse triangle gives |d_j|>|q_j|/4; the phase bound gives |delta_j/q_j|<=4 eps_j. The stated p and t bounds follow using kappa_j<j/4 and the q ratio. The explicit ratio eps_(j+1)/eps_j=64/[(2j+1)(2j+3)] is correct and below 1/1000 for j>=128.
6. The claimed interval head inverse bound <13 and the claimed exact rational perturbation bound are computational premises, not established in this sub-audit. If those independently checked claims hold, the Neumann-series argument is valid on bounded complex sequences with the coefficient-l1 norm. The cited weaker inverse bound 10^6 is sufficient for the displayed <10^-94 contraction estimate.
7. The forcing f is factorial: the inverse d loses at most the fixed exponential (b/a)^j, while the numerator is factorial. Once x is bounded, rearranging the recurrence makes its tail bounded by factorial forcing plus a polynomial multiple of eps_(l-2), hence factorial. Fixed index shifts and polynomial factors can be absorbed in the exponential constant.
8. The reconstruction formula for conj(c_j) is the wall relation solved directly for that coefficient. Its tails are factorial, so both walls and both poles follow from uniformly differentiable angular convergence. In particular u has the rho^2 zero at the poles. No M13/M24/M35 or higher-jet result is required for these deductions.

### Lemma 2 (2312–2373): uniform radial remainders

1. Keeping the first two normalized j-series terms leaves at most w^2 exp(w)/2 with w=r^2/[2(2l+3)]. Expanding that denominator gives the claimed -r^2/(4l) term with a uniform O(l^-2) remainder.
2. Reversing the finite Hankel sum produces exactly a_(l,s)=product_(v<s)(1-v/l)/(1-v/(2l)); the powers and the common factor -i B_l r^(-l-1)e^(ir) are correct.
3. In the regime s^2<=l, put u_v=v/(2l-v). Expanding product(1-u_v) gives a quadratic error controlled by (sum u_v)^2 exp(sum u_v)/2, while the difference between sum u_v and s(s-1)/(4l) is O(s^3/l^2). In the complementary regime the bound 0<=a<=1 gives the claimed generous polynomial majorant. The same majorant controls the omitted s>l terms when a is replaced by zero. Thus (12) and summability of its remainder are justified, including finite low l by increasing no asymptotic constant.
4. The exponential moment of (s+1)^4 is e^r(r^4+10r^3+25r^2+15r+1), agreeing with (13). Summing 1-s(s-1)/(4l) gives e^(-ir)(1+r^2/(4l)), proving the Hankel and y asymptotics.
5. For l>=128, |j_l/h_l|<eps_l<1 on 0<r<=8 excludes any zero of y_l there; continuity from the known negative small-r behavior fixes its sign. Applying |y|=|h|sqrt(1-|j/h|^2) retains the q-ratio margin for Q.
6. Quotient expansions give Q_l=alpha^(l+1)(1+(b^2-a^2)/(4l)+O(l^-2)) and Q_(l+2)/Q_l=c(1+O(l^-2)). In theta_l the a contribution is exponentially smaller than the b contribution, giving the displayed positive asymptotic. Its positivity is only claimed asymptotically, as needed.

### Proposition 3 (2374–2422): actual factorial leading tail

1. The recurrence and the p,t bounds give (16). Its remainder divided by the displayed factorial leading term is superpolynomially small, since eps contains two double-factorial denominators while the proposed leading term contains one.
2. In f_l the G_(l+2) numerator contribution is relative O(l^-2); the Q_l j_l(a) contribution is exponentially small relative to j_l(b). Also d_l=-(1-c)Q_l(1+O(l^-2)) up to a superpolynomially small phase correction. Therefore f_l has the negative phase and coefficient in (17). The 1/l correction is the sum of the j_l(b) correction and the reciprocal-Q correction, namely -(2b^2-a^2)/(4l).
3. f_l/f_(l-2)=O(l^-2). Since (-i)^(l-2)=-(-i)^l, f_(l-2)-f_l yields the positive coefficient C_a in (14).
4. Multiplication by h_l(r)/h_l(a) adds (r^2-a^2)/(4l), producing -(2b^2-r^2)/(4l). The leading constant is C_a(a/r)^3=b a^2/[2r^3(1-c)], exactly C_r. All these quotient operations have denominators bounded away from zero in sufficiently large degree.

### Proposition 4 (2423–2562): factorial-cubed correction, exact order and type

1. The identities q-Q=-Q theta/(eta+i) and delta=2iQ theta/(1+eta^2) follow by direct complex division. Comparison of the f and f0 quotients gives |f-f0|<=C theta |f0|, since G0_j is comparable to j_j(b) and the adjacent numerator ratio is O(j^-2).
2. Subtracting x0 from the recurrence gives (26) with its displayed signs. Every term is factorial-cubed after using factorial x and square-double-factorial theta; polynomial factors and fixed shifts can be absorbed into K^l. This first establishes (19), independently of any leading-term assertion.
3. Set j=l-2. Relative to p_j x0_j, the forcing comparison error is O(j^-3): it has theta_j f0_j, whereas p_j x0_j has j theta_j x0_j and f0_j/x0_j=O(j^-2). The terms with x_(j+2) are O(j^-6) relative, and the remaining shifted term is smaller. Replacing x_j by x0_j is superpolynomially small after (19). The leading p coefficient itself has relative O(j^-2), so the full relative O(l^-2) in (20) is justified.
4. The phase is correct: x0_(l-2) has phase -(-i)^l and p_(l-2) has leading phase -i, yielding i(-i)^l times a positive H_l. The three double-factorial indices in H_l agree with theta_(l-2) and x0_(l-2).
5. The transport correction (28) is exact. Its size relative to the transported R_l is O(l^-7), from theta_l/theta_(l-2)=O(l^-4), x0_l/x0_(l-2)=O(l^-2), and the extra factor kappa_(l-2)~l. This holds uniformly on the closed shell since |eta_l(a)-eta_l(r)|<=C theta_l there.
6. The logarithmic coefficient formula is log H_l=l log(beta b^2/8)-3 log(l!)+O(log l). Transport replaces beta by gamma_r. The leading coefficient of P_l'' is (2l-1)!!/(l-2)!, supplying the further factor 2^l up to a polynomial factor. Thus the relevant exponential-series variable is (gamma_r b^2/4)R=(b^4/(4r))R.
7. The Legendre integral bound and a unit-circle Cauchy derivative bound provide an upper majorant equal to a polynomial factor in l times this variable^l/(l!)^3, with a relative O(1/R) change in its base. Stirling bounds place the maximum at l~((b^4/(4r))R)^(1/3); summing the two factorial tails and the central window gives logarithm <=3((b^4/(4r))R)^(1/3)+o(R^(1/3)). One can make the stated ratio argument explicit using l^C T^l/(l!)^3, so it does not require any monotonicity of the unspecified O(log l) remainder.
8. On z=iR every coefficient of (-i)^l P_l''(iR) is negative real. Consequently the leading i(-i)^l H_l contribution has one imaginary sign; the relative complex O(1/l) error cannot change that sign in sufficiently large degree. The leading monomial of one saddle degree gives the matching exponential lower bound. The finite head is a polynomial and cannot cancel that bound. The claimed exact order 1/3, type 3[b^4/(4r)]^(1/3), and directional limit therefore follow.

### Proposition 5 (2563–2633): actual source commutator

1. The outgoing derivative multiplier is lambda_n=h_n'/h_n. The incident correction is (2n+1)i^n(j_n'-lambda_n j_n)=-i(2n+1)i^n/(r^2 h_n), since j_n y_n'-j_n' y_n=1/r^2. Conjugating and subtracting from v_r produces exactly the minus-i radiation term in (30). It also gives Im lambda_n=1/(r^2|h_n|^2)>0.
2. At a wall u=rho^2 E* and v=rho^2 E. Hence 2 Im(vu_r+uv_r)/(A rho), divided by rho, equals (E*B-EB*)/(i A). This is the stated entire identity; it uses the actual two-wall relation and does not differentiate that relation before restricting to the walls.
3. Differentiating the normalized finite sum multiplies its summable majorant by at most s/a (and differentiates the entire prefactor), giving a uniform derivative remainder. Thus lambda_n=-(n+1)/r+r/(2n)+O(n^-2) and lambda_(n+2)-conj(lambda_n)=-2/r+O(n^-2) are justified.
4. The leading parity-tail contribution is 2(2n+1)(-2/r)X_(n+2), with X_(n+2)/X_n=-gamma_r^2/[(2n-1)(2n+1)](1+O(n^-1)). It equals 2 gamma_r^2 X_n/(rn)(1+O(n^-1)). At a the plane term is exponentially smaller because a<beta; at b the plane term is larger by one polynomial power and has negative rotated real sign. Both formulas in (32) follow.
5. The text correctly refuses to infer a nonlinear lower bound from the separate first-field and B asymptotics: the relevant leading phases coincide and can cancel in E*B-EB*.

### Proposition 6 (2634–2700): necessary QTAIL growth bound

1. Factorial angular series make E and B entire of finite exponential type. Products and coefficient conjugation preserve this class. Applying Rodrigues to an entire antiderivative gives factorial P_l' coefficients; multiplication by geometrically decaying Q_l preserves convergence. Thus Phi is entire of finite exponential type without assuming QTAIL.
2. The scalar quotient (35) depends on the upstream exact outgoing scalar wall equations. For l>=128, Q_l is already defined and positive. Extending the quotient assertion to all l>=2 also uses the submitted S3 nonvanishing of y_l(a), which the root is auditing separately.
3. Independently, the Dirichlet determinant is nonzero for l>=2. On (a,b), z=rj1(r) has no interior zero and solves -z''+2z/r^2=z. Its ground-state factorization proves nonnegativity of the l=1 Dirichlet quadratic form, first on compactly supported tests and then on H_0^1 by density. Adding [l(l+1)-2]/r^2 is strictly positive on every nonzero test, excluding a nonzero Dirichlet solution at eigenvalue 1.
4. The stated resonance compatibility agrees with the flux calculation. Azimuthal integration of Im(conj(F)F_r) at a wall gives 2pi Im(vu_r+uv_r)=pi A rho g. Since integral_(−1)^1 rho^2 P_l' dt=(4/3)delta_l1, the flux equality gives b^2 A_b g_b,1=a^2 A_a g_a,1. This is a finite-degree identity, not a high-tail constraint.
5. Rapidity of s_l h_l(a), the upper bound on |j_l(b)-Q_l j_l(a)|, and the Hankel lower bound give exactly (36), with all rapid weights retained. B_l(2l+1)!! differs from 4^l(l!)^2 by a polynomially bounded factor, so the exponential-series variable after the Legendre bound is (ab/2)R+O(1).
6. The inequality sum T^l/(l!)^2<=exp(2sqrt(T)) follows from binomial(2l,l)<=4^l. Polynomial factors are handled by the arbitrary rapid weights or absorbed without changing the square-root type. This yields the claimed limsup <=sqrt(2ab). It is a necessary condition only; no converse is claimed.

### Tail scope and METHOD (2701–2862)

The first open arrow is explicitly the actual dgamma lower bound after all source cancellations. It is not inferred from the first-field remainder. The auxiliary E=B examples really annihilate Im(conj(E)B), even with an exact order-1/3 correction. Adding exp(+id z), 0<d<c, to exp(-ic z) preserves the leading coefficient asymptotic but changes growth in the opposite direction, so that inference test is valid. The reported diagnostics are expressly rounded finite computations and not proof premises; their byte/output accuracy belongs to the root reproduction audit. No new mathematical conclusion is drawn from those numbers here.

## ACTUAL_SOURCE_COMPLETE_PROOF, in textual order

### Definitions and Lemma 0 (2869–3086)

1. The definitions reuse the actual u,v,E,X,B,g and Q from the previous proof, with real rotated components i^l X_l=U_l+iV_l and i^l[P_l]B=D_l+iT_l. These components are not confused with the physical total obstacle field.
2. The recurrence reconstruction and all high-tail estimates repeat the checked tail argument, with the same pending exact M02 certificate boundary. Rotation of the sharp correction gives positive V_(j+2) and the factor (a/r)^2 in (6), because the transported degree j+2 divided by the transported degree j is (a/r)^2(1+O(j^-2)).
3. Formula (13) has the correct three double factorials. Taking its degree-two ratio gives V_(l+2)/V_l=gamma_r^2 b^4/(64l^6)(1+O(l^-1)), and its degree-one ratio gives gamma_r b^2/(8l^3)(1+O(l^-1)). The lower-order relative errors do not affect these claims.
4. From X_b=q X_a, the real relations are U_b=Re(q)U_a-Im(q)V_a and V_b=Im(q)U_a+Re(q)V_a. Here Im(q)=Q theta/(1+eta^2), Re(q)-Q=-Q theta eta/(1+eta^2), and theta_l U_l/V_l=O(l^-7). Therefore V transport has relative O(l^-7), while the U error is superpolynomially small and may be weakened to O(l^-8). These are the uniform statements in (8).

### Lemma 1 (3087–3143): signed angular kernel

1. Weighted orthogonality is integral(1-t^2)(P_l')^2=2l(l+1)/(2l+1), giving the coefficient in (14). The degree and parity restrictions l<=m+n-1 and m+n-l odd are correct.
2. Differentiate P_m'=sum_(j=m-1,m-3,...)(2j+1)P_j. The j=0 derivative vanishes. For each remaining j, the integrated Legendre product identity gives integral(1-t^2)P_l'P_j'P_n=[l(l+1)+j(j+1)-n(n+1)]G(l,j,n). The factor is correct for G=(1/2)integral P_lP_jP_n; no factor 2 is missing. This proves (15).
3. Comparing leading monomials gives K(l,m,n)=m(m-1)L_m L_n/(l L_l) at l=m+n-1. Taking L_(s+1)/L_s=(2s+1)/(s+1) gives the exact shift ratio (17).
4. The counterexample P_2''P_n=3(P'_(n+1)-P'_(n-1))/(2n+1) follows from the derivative recurrence and correctly demonstrates a negative lower-degree coefficient.
5. DLMF 34.3.19/34.3.21 is a cited external source. Its exact statement requires the root's arxiv-first and primary-web reference check. No retrieval was performed by this sub-agent because the task forbade additional model calls; the available theorem-search tool and exact reference were sent to the root. The kernel results (14)–(17) themselves have the self-contained derivation just checked, independent of the cited 3j interpretation.

### Lemma 2 (3144–3178): exact real and imaginary commutators

Rotate the earlier exact commutator by i^n. For same parity j,n, i^n(-i)^j=(-1)^((j-n)/2). Also -i/conj(h_n)=(y_n-i j_n)/|h_n|^2. The diagonal term -2i n(n-1)sigma_n(U_n+iV_n) has real part +2n(n-1)sigma_n V_n and imaginary part -2n(n-1)sigma_n U_n. The tail's real and imaginary parts are respectively (zeta_j-zeta_n)U_j-(sigma_j+sigma_n)V_j and (zeta_j-zeta_n)V_j+(sigma_j+sigma_n)U_j. These checks give every term and sign in (19)–(20). Factorial decay times polynomial radial multipliers proves absolute convergence.

### Lemma 3 (3179–3238): U,V,D,T asymptotics

1. The adjacent V term in T_n is 2(2n+1)(2/r+O(n^-2))V_(n+2)=(8n/r+O(1))V_(n+2). All later same-parity V terms are bounded by C n V_(n+4), from the O(n^-6) adjacent ratio and the linear growth of zeta_j-zeta_n. The corresponding U contribution to D_n divided by U_n is 2 gamma_r^2/(rn)(1+O(n^-1)).
2. At a, the sigma terms divided by n V_(n+2) are a fixed polynomial times alpha^(2n), so they are exponentially smaller. The plane term is smaller as well. This gives T_j(a)/V_(j+2)(a)=8j/a+O(1) and then the first formula in (23). The real plane term has base a<beta and cannot alter D_n(a)'s leading term.
3. At b, the diagonal -2n(n-1)sigma_n U_n dominates the V tail by a factor comparable to n. The remaining sigma tail is smaller by O(n^-3), using sum U_(n+2s)=O(U_n/n^2) and its outside factor O(n) rather than O(n^2). The plane term is also relatively O(n^-3) because j_n(b)/U_n(b)=O(n^-2).
4. The 1/j corrections in j_j(b)y_j(b) cancel, yielding j_j(b)y_j(b)=-1/[b(2j+1)](1+O(j^-2)). The a contribution to theta is exponentially small. Thus sigma_j(b)/theta_j=(2j+1)/b(1+O(j^-2)). Division by V_(j+2)=c 2kappa_j theta_j U_j/(1-c)(1+O(j^-2)) gives the diagonal quotient -2(1-c)(2j+1)^2/(cb)+O(1). An O(j^-2) relative error here is exactly O(1), so the claimed precision is sufficient for Theorem 7.
5. Adding the adjacent V tail gives the second formula in (24). Multiplying by the V degree-two ratio gives the stated n^-4 outer-wall T/V coefficient. The leading D plane term at b divided by C_b b^(n-2)/(2n-3)!! is -b/C_b=-2b(1-c)/c, agreeing with (22). All tails use constants uniform beyond a single sufficiently large degree.

### Lemma 4 (3239–3284): full odd-degree source

1. For odd l, the kernel parity restriction makes m+n even. Direct multiplication gives conj(X_m)B_n-X_m conj(B_n)=2i(-i)^(m+n)(-1)^m(U_mT_n-V_mD_n). Thus the UD and VT products cancel exactly; both UT and VD remain.
2. In the UT term the bijection old(m,n)=(new n+2,new m-2) maps the complete index range onto new m>=2,new n>=0. The total degree is preserved and the sign is unchanged because m+n is even. It has no missing boundary terms.
3. Writing m+n=l+1+2s gives (-i)^(m+n)=(-1)^((l+1)/2+s), proving every sign and the overall factor 2 in (27).
4. For fixed l, the integral definition bounds K(l,m,n) by C_l times a polynomial in m; |P_n|<=1 on the integration interval. The factorial bounds on all four coefficient sequences make the double sum absolutely convergent before signs. Therefore all lower shells and finite low indices are present, and the regrouping is justified. The s=0 shell is not mistaken for the whole coefficient.

### Lemma 5 (3285–3336): exact volume identity

1. At a wall u=rho^2 E*, so W=2rho Im(uE)=0. Differentiating the actual fields before restricting gives W_r=2rho Im(u_r E+u E_r)=A_r g_r.
2. For the spherical amplitude rho^m f(t)e^(im phi), the angular operator is rho^m e^(im phi)[rho^2 f''-2(m+1)t f'-m(m+1)f]. Combining the m=0 u equation and m=2 E equation, the m=1 product operator yields exactly
   `-uE + 2u_r E_r + r^-2[2rho^2 u_t E_t + 2t(u E_t-u_t E) + 4uE]`.
   The radial product contributes -uE after adding the Helmholtz +1 term. The angular cross operator contributes the displayed 2t and +4 terms; their signs and coefficients are correct.
3. Projection makes W_l satisfy the scalar radial equation with forcing S_l and zero endpoints. The previously checked positive quadratic form proves the determinant nonzero for l>=2, so the boundary data for z_l have a unique solution. Direct endpoint substitution in the displayed j/y expression for z_l gives Q_l/(a^2 A_a) and 1/(b^2 A_b).
4. Green's identity gives integral r^2 z_l S_l=[r^2(z_l W_l'-z_l'W_l)]_a^b. The endpoint values reduce this to g_b,l-Q_l g_a,l with the correct subtraction sign. Uniformly differentiable factorial convergence on the compact shell justifies projection and integration.
5. Since Q_l>0 and A_a<0<A_b, z_l has opposite endpoint signs. The proof correctly draws no positive-kernel consequence.

### Lemma 6 (3337–3359): unsigned maximal-term scale

The exact top-kernel ratio on changing (m,n) to (m+1,n-1) is (2m+1)n/[(m-1)(2n-1)]. The coefficient ratios are V_(m+1)/V_m=gamma_a b^2/(8m^3)(1+O(m^-1)) and U_(n-1)/U_n=(2n-3)/gamma_a(1+O(n^-1)). Their product is b^2 n/(4m^3)(1+O(m^-1+n^-1)). On fixed windows delta l^(1/3)<=m<=C l^(1/3), n=l+1-m, this tends uniformly to b^2 l/(4m^3). Ratios have the required strict signs on the two sides of a fixed relative neighborhood of the stated cube-root scale. This proves the claimed local unsigned scale only, without a global maximum or signed-saddle assertion.

### Theorem 7 (3360–3428): uniform matched top amplitude

1. The U degree-two ratio improves to (35) with relative O(n^-2): the explicit 1/n correction changes by O(n^-2) under a fixed shift, and the remainder is also O(n^-2). Multiplication by the exact kernel ratio cancels (2n+1) and leaves gamma_r^2(2n+3)/[(2n-1)(2m-1)(2m-3)].
2. At a, T_(m-2)/V_m=8m/a+O(1). Division by (2m-1)(2m-3) yields 2beta^2/(am)+O(m^-2+n^-1). Subtracting D_n/U_n=O(n^-1) gives (36).
3. At b, the shift j=m-2 gives exactly -2(1-c)(2m-3)^2/(cb)+8m/b+O(1); the difference between 8(m-2)/b and 8m/b is absorbed in the uniform O(1).
4. Multiplication gives a constant -2b(1-c)/c times (2m-3)/(2m-1) and a second contribution 8bm/[(2m-1)(2m-3)], up to the (2n+3)/(2n-1) factor and controlled errors. Expanding the two m ratios produces a combined 1/m coefficient 2b[(1-c)/c+1]=2b/c. The constant cancels D_n(b)/U_n(b) exactly at the precision needed, leaving (38) with uniform O(m^-2+n^-1).
5. On the top shell m+n=l+1, Q_m Q_n/Q_l has power alpha^((m+1)+(n+1)-(l+1))=alpha^2, not alpha^0. The detailed transport errors are O(m^-7+n^-8); radial Q expansions give alpha^2(1+O(m^-1+n^-1)). Multiplying these errors by the surviving O(1/m) bracket leaves O(m^-2+n^-1).
6. Consequently M_l=Q_l K V_m(a)U_n(a)[Lambda/m+O(m^-2+n^-1)] with Lambda=2[b/A_b-beta^2/(a A_a)]=2[b/A_b-b^4/(a^3 A_a)]. Since A_a<0<A_b, Lambda is strictly positive. No loss of its sign or missing alpha^2 factor was found.
7. The expansion is uniform for all sufficiently large m,n. Dividing its absolute error by Lambda/m gives O(m^-1+m/n). For delta l^(1/3)<=m<=C l^(1/3), this is O(l^-1/3), and the positive factors Q_l,K,V_m,U_n justify positivity of each matched summand there. The m/n->0 hypothesis is used for relative vanishing outside those specific windows; it is not silently omitted.

### Actual scope and METHOD (3429–3628)

The exact inference test sum_(m>=0)(-1)^m(m^3+x)x^m/(m!)^3=0 is correct: shifting the m^3 contribution produces -x times the same entire series as the other term. Thus positive unsigned amplitudes at the cubic scale do not imply a nonzero signed sum.

The METHOD identities gamma_a alpha=gamma_b and tau_a alpha^(1/3)=tau_b follow from gamma_r=b^2/r and tau_r=3[b^4/(4r)]^(1/3). The unshifted outer-wall bracket proportional to 2-b^4 n^2/(8m^6) follows by swapping UT indices without the two-step shift: the top-kernel ratio is n(n-1)/[m(m-1)], while T_m/V_m has leading -(1-c)b^7/(8a^2 m^4). After division by b(1-c)/c this gives the displayed bracket. It vanishes on m^3=b^2 n/4, consistently illustrating why the exact shifted calculation is preferable.

The remaining METHOD claims faithfully distinguish the matched summand estimate, unsigned scale, all-shell identity, exact volume expression, finite diagnostics, and missing signed estimate. The finite numerical values were not checked in this mathematical sub-audit and were not used as premises. Their raw-output matching and source provenance are retained as root responsibilities.

## Dependency boundary and first open arrow

Pending root checks, not silently assumed verified by this sub-audit:

- exact current M02 executable-byte and raw-certificate binding;
- exact root isolation, interval LU, inverse bound <13, all-degree perturbation norm, and finite low d_j nonvanishing;
- the upstream scalar S1–S3 equations, including y_l(a) nonvanishing for all l>=2;
- required external-reference retrieval for DLMF 34.3.19/34.3.21;
- documentary and rounded-output reproduction claims.

The first openly unresolved mathematical arrow remains:

> Prove a lower bound on an unbounded sequence of the complete signed odd-degree coefficients (actual-source (27)), including every lower shell and the exact two-wall multiplier, that violates the QTAIL weighted bound (40).

No implication from matched-summand positivity to this lower bound has been accepted here, and no original physical endpoint conclusion follows from the bounded audit.

## Reproduction instructions for this audit record

Read the four stated sections of the current prompt in textual order. Check each displayed algebraic identity using the definitions preceding it; use the explicitly stated factorial majorants before rearranging sums. Independently reproduce the finite computational premises from the root's V3 byte-recovery tree using only the authorized installed interpreter. The latter source execution is deliberately outside this sub-audit. This record contains no fresh numerical certificate or executable claim.
