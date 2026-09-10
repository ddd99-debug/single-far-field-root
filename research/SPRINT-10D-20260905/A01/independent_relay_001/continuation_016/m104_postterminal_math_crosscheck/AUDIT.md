# Independent post-terminal mathematical crosscheck of M104

This is a bounded AUTHOR crosscheck, not a new native verification, a new model consensus, or a global acceptance of M104. The terminal status reported by the root is provenance only. I found no additional false implication or unresolved analytic gap in the assigned chain, after the complete reads and reconstructions specified below. The conclusion of this note is restricted to the analytic B17-to-actual/central-type-to-QTAIL interface. The root is separately checking the exact actual-solution finite certificate, its full antecedents, and the original moment instance. Those tasks have not been silently replicated or certified here.

## 1. Exact objects, reading scope and provenance

The run under review is `20260910T213931Z_05f1d1aa2cd7`. I read the complete 27457-byte `borel_audit/audit.md` and 20274-byte `composition_crosscheck/composition_crosscheck.md`. Their own favorable labels are not premises. I then checked their arguments against complete public source files S014 (26777 bytes, the SIGNED proof), S016 (30068 bytes, N1–N22), and S019 (30820 bytes, the composition). S014 is NOT the older actual-source proof despite the similar provenance grouping. This identification was made from the actual input binding.

For the whole B17 premise I additionally read complete S001 (SOURCE_DEFINITION), S002 (K1–K17), S004 (B1–B19), S006 (operative E1–E7), and S009 (the exact domain-precision diff), and the complete current STATEMENT and FRESH_SCOPE. `READING_RECORD.json` records actual tool receipts and coverage. `SOURCE_BINDINGS.json` and the byte-exact private snapshots bind each read file. The initial combined report output was truncated; its missing/uncertain coverage was closed by separate full/ranged reads. Merely hashing a file is not recorded as reading its proof.

I did not run any mathematical driver, read M105R, call a model or verifier, alter any public/native source, review all M104 transport/session evidence, or reread the whole generic M02 certificate source and raw report in this bounded task. S014 and S019's analytic descriptions of the actual inverse were read; the independent finite/infinite certification assigned to the root remains a separate scope. Likewise, the native Borel report's discussion of T1–T5 and the all-orders example is not a claim that I newly audited their full original source files here. Neither is needed as an unproved premise in the direct K/B-to-composition deductions below.

All formulas use the same dimensionless radius r=k|x|, with a<b the first two positive zeros of j1. Write alpha=a/b, c=alpha^2, gamma_r=b^2/r, A_r=j1'(r)=cos r at r=a,b. Thus A_a<0<A_b. The incident path is precisely I_epsilon=(1-epsilon)j1(r)chi+epsilon exp(irt), chi=sqrt(1-t^2) exp(i phi). Its second incident derivative is zero. No assertion about a different incidence path or every first variation is imported.

## 2. Source identification before any growth argument

Let x be the unchanged bounded forced m=0,2 solution specified in the statement. Its coefficients, reconstructed c_l, and the field F=u+v exp(2i phi) are identical in S014, S016, and S019. In particular, rotation z_l=i^l x_l of the original tridiagonal equation gives

    z_l=-phi_(l-2)-phi_l-p_(l-2)z_(l-2)
                    +(t_(l-2)-p_l)z_l+t_l z_(l+2).

Both shifted signs follow from i^2=-1. The high real comparison is u_l^0=-phi_(l-2)^0-phi_l^0 for l>=130, with zero prescribed comparison entries below 130. The forcing formulas start at 128; the first imaginary approximation and its commutator start at 132. These are identical cutoffs in S001, S016, and S019. The actual forced head is never set to those comparison values.

The second-derivative convention is U_epsilon=U_seed+epsilon W+(epsilon^2/2)V+o(epsilon^2), r_epsilon=r+epsilon H+(epsilon^2/2)K+o(epsilon^2), W=F-U_seed. The second wall equation is

    V+2H W_r+H^2 (U_seed)_rr+K (U_seed)_r=0.

At a wall (U_seed)_r=A_r chi, (U_seed)_rr=-2A_r chi/r, and H=-F/(A_r chi) is real. Dividing by chi and taking imaginary parts removes the pure-height terms and the -A_r chi part of W_r. The m=1 projection therefore requires exactly

    g_r=2 Im(u v_r+v u_r)/(A_r rho), rho=sqrt(1-t^2).

The complete wall identity u=rho^2 E_r^*, v=rho^2 E_r and B_r=v_r-(u_r)^* gives

    G_r=g_r/rho=(E_r^* B_r-E_r B_r^*)/(i A_r).

This is differentiation of the actual field before wall restriction. The apparent polar denominator disappears from the right side. No differentiating an equality valid only at the two radii is used.

Put S_l(w)=i^(-l)P_l(iw), i^l X_l=U_l^act+i V_l and i^l[P_l]B_r=D_l^act+i T_l. Then

    E_r(iw)=-(U_r^act{}''(w)+i V_r''(w)),
    E_r^*(iw)=-(U_r^act{}''(-w)-i V_r''(-w)).

The corresponding B and B* formulas have a plus and a minus iT respectively. Substitution in G and its even AVERAGE gives

    C_r^act=Ev[V_r''(-w)D_r^act(w)-U_r^act{}''(w)T_r(-w)]/A_r,
    Ev f=f(w)+f(-w).

The sum Ev here is consistent with the average used in extracting G: the difference of conjugate products has already supplied the factor two. It is not a missing or additional factor in the definition of g. Because P_l'(iw)=i^(l-1)S_l'(w),

    Psi_act=C_b^act-Q C_a^act
           =sum_(l odd>=1) i^(l-1) dgamma_l S_l'(w).

Even Taylor degree corresponds to ODD original l. The l<=127 part is an actual polynomial of degree at most 126. It is neither omitted nor identified with a finite radiation amplitude multiplied by an exponential.

## 3. The complete Q and its two different uses

The operator acts on S_l', not S_l. For L=(1+w^2)D^2+4wD+2, the eigenvalues on S_l' are lambda_l=l(l+1), whereas L w^N=(N+1)(N+2)w^N+N(N-1)w^(N-2). Triangular resolvent expansion or finite interpolation therefore gives

    n! [w^n]Qf=sum_(j>=0)(n+2j)! f_(n+2j) Delta_(n,j),

where Delta is the divided difference of Q_(n+1),...,Q_(n+2j+1) at their lambda nodes. For h!=k the node separation is

    2|h-k|(2n+2h+2k+3)>=(4n+10)|h-k|.

The minimum h+k is 1, so this last inequality includes n=0. Barycentric denominators and |Q_l|<=M alpha^(l+1) imply

    |Delta_(n,j)|<=M alpha^(n+2)(1+alpha^2)^j/[(4n+10)^j j!].       (A)

All low eigenvalues remain present. Taylor approximation plus Rodrigues applied to an entire primitive supplies arbitrarily strong geometric spectral bounds on each compact disk and identifies the infinite formula with the original spectral action. The summable j majorant makes it locally uniform. This is not an assignment of a new triangular surrogate operator.

There are two estimates to distinguish.

* If |f_n|<=C K^n/(n!)^s, s>=1, substitution in (A) gives the prefactor C M alpha^(n+2) K^n/(n!)^s times

      sum_j [K^2(1+alpha^2)/(4n+10)]^j/j!
                         * [n!/(n+2j)!]^(s-1),

  bounded uniformly in n. Hence Q preserves the uncarried Taylor class E_s.
* If n!|f_n|<=C gamma^n(n+1)^d exp(A n^p), 0<p<1, use subadditivity of n^p and (n+2j+1)^d<=(n+1)^d(2j+1)^d. After extracting (alpha gamma)^n(n+1)^d exp(A n^p), the whole remaining sum is bounded by

      sum_j [gamma^2(1+alpha^2)/10]^j (2j+1)^d exp(A(2j)^p)/j!.

  This is finite and independent of n. It retains the EXACT carrier base.

A logical precision in reading the Borel report is useful: letting a coefficient rate A decrease to an input type proves a type inequality, not a uniform endpoint coefficient constant at the limiting rate. For example the even function cosh(gamma w) already allows polynomially weighted variants w^(2d)cosh(gamma w) with type gamma but no bound n!|f_n|<=C gamma^n. The proof does not need that invalid endpoint inference. The smaller-output-type use in B9 is a type statement; the actual mixed-error bound uses the second, direct estimate and the sharp input bound in Section 4 below. Thus this distinction creates no missing arrow.

## 4. Actual-to-explicit errors: exact filtration and exact carrier

For degree sequences S_s means C K^l/(l!)^s. Fixed shifts and polynomial/geometric weights preserve it. A weighted upper tail preserves it by (n+j)!>=n!j!. If an output-index S_s factor multiplies an S_t tail, exponents add. In contrast, ordinary entire-function multiplication is coefficient convolution and preserves a common weaker E_s; it does not add factorial exponents. The angular transform preserves the class because S_l has nonnegative coefficients with S_l(1)<=3^l. These estimates cover every lower Legendre monomial and every finite input entry.

The exact identities h=y(eta+i), eta'=-1/(r^2 y^2), and theta_l(r)=eta_l(a)-eta_l(r) yield

    (h_l(r)/h_l(a))/R_l(r)
      =1-theta_l(r)eta_l(a)/(1+eta_l(a)^2)
                           +i theta_l(r)/(1+eta_l(a)^2),
    sigma=sigma^0/(1+eta^2),
    zeta=lambda^0-eta sigma^0/(1+eta^2).

Here eta,theta,sigma^0 lie in S_2; therefore sigma-sigma^0 is S_6 and zeta-lambda^0 is S_4. Normalized forcing denominators have constant modulus at least 1/4 since Q_(j+2)/Q_j<3/4. A fixed small complex polydisk in the four eta variables gives uniform rational Taylor remainders. Negating the real eta variables conjugates those rational functions, so real corrections are even and imaginary corrections odd. The explicit polynomial factors are kept outside these uniform bounds.

Since the ACTUAL z is S_1, the rotated recurrence first gives z-u^0 in S_3. Taking its real part a second time gives Re z-u^0 in S_5: Re p times Re z has exponents 4+1, and Im p times Im z has 2+3. Exact transport gives U^act-U^0 in S_5 and V in S_3. In the actual full commutator, all zeta differences, sigma sums, alternating tails and incident terms agree between the three sources. Subtracting the real comparison yields D^act-D^0 in S_5. The apparently growing plane factor is handled by the exact identity

    y_n(sigma_n-sigma_n^0)=-eta_n^2/[r^2 y_n(1+eta_n^2)] in S_5.

One must not bound y_n itself by a small sequence. The mixed-tail estimate handles a correction at either the output or the summation index. The actual imaginary commutator T lies in S_3.

The first imaginary forcing coefficient has the PLUS sign: from (N+iB)/(2(DeltaQ-i e)) it is B/(2DeltaQ)+N e/(2DeltaQ^2). Subtracting its explicit first-radiation recurrence leaves exponents 7, 6+1, 2+5, and 4+3. Transport and the full commutator give V-V^1,T-T^1 in S_7. No substituted-head equation was solved in this argument; fixed finite differences belong to every class with suitably enlarged, finite constants.

The TWO exact subtractions are consequently

    H3=Psi_act-Psi_0
      =(J_b-QJ_a) in E_3,
    J_r=Ev[V''(-w)(D^act-D)(w)-(U^act-U)''(w)T(-w)]/A_r;

    M7=Psi_0-Psi_1=Z_b-QZ_a,
    Z_r=Ev[(V-V^1)''(-w)D(w)-U''(w)(T-T^1)(-w)]/A_r.            (B)

H3 pairs E_5 real differences with E_3 imaginary factors. It does NOT multiply an uncontrolled E_3 by an exponential carrier. M7 does multiply E_7 radiation differences by the fixed comparison carriers. The composition's M7 is exactly S016's mathcal E_7 in N19; it is not S016's later M7=M-M1 in N22. Equations (B) remove the naming ambiguity.

For M7, sharp coefficient bounds must be proved rather than inferred from exponential type. The real comparison obeys |U_l^0(r)|<=C gamma_r^l/(2l-3)!!, with only polynomial extra weights for D_l^0. The entire D parity tail has the same form since |lambda_(n+2s)^0-lambda_n^0|<=C(s+1), and its plane term is admissible because r<=gamma_r at a,b. In the angular sum the exact cancellation for s>=1 is

    (n+1/2)_s/(n-1/2)_(2s)
       =1/[(n-1/2)(n+s+1/2)_(s-1)] <= (n-1/2)^(-s).

It is used only for sufficiently large n; finite Taylor coefficients are retained by constants. Extra polynomial weights cost (n+1)^d(2s+1)^d, and the complete exponential s series is uniformly bounded. Since L_n/(2n-3)!!=(2n-1)/n!, fixed derivatives also satisfy

    n!|[w^n]U_r''|+n!|[w^n]D_r|<=C(n+1)^d gamma_r^n.

Convolution with E_7 now gives gamma_r^n(n+1)^d exp(K n^(1/7)) by bounding the falling factorial (n)_m by n^m and the sum of (Kn/gamma_r)^m/(m!)^7 by exp(C n^(1/7)). Apply the second full-Q estimate in Section 3. Since gamma_b=alpha gamma_a=b,

    Psi_act=Psi_1+M7+H3,
    |H3_n|<=C K^n/(n!)^3,
    n!|M7_n|<=C b^n(n+1)^d exp(K n^(1/7)).                     (C)

Every quantity is one fixed entire function. There is no varying-N family or extra path-approximation error in (C).

## 5. Independent checks of the WHOLE B17 premise

The Borel audit does not establish B17 by a sign of one coefficient. Its operative argument can be reconstructed as follows.

First, K5 is the complete integer normalized-Y series. Its n=0 and n=1 values are cos r and cos r+r sin r and its coefficient recurrence is the defining radial recurrence. For k>=floor(n/2), (k+1)|n-1/2-k|>=n/4. Thus at n>=128, r<=8 the entire tail, including the half-integer sign crossing, has ratio at most 1/2. The retained factorial bound gives exp(-n log n+O(n)). Beta integration only of the finite retained part, followed by its full kernel tail estimate, gives one entire kernel and actual O_T(e^(-Tn)) error for EVERY fixed T. This does not assert a divergent global Laplace integral exists.

Second, K12 needs more than compact normal convergence of formal kernels. E1 supplies the missing explicit quantitative step: inverse rational factors are finite convolutions of exponentials whose rates are in [3/2,2s+1/2]. After finitely many derivatives their positive-axis bounds are finite sums of

    C(1+s)^D e^(-3v/2) v^(m_s-1-h)/(m_s-1-h)!.

Integrating against e^(-nv/2) gives (n/2+3/2)^(-(m_s-h)). The weighted all-s sum is geometric for parity above a fixed n_* and factorial-geometric for angular. On the whole complementary region u+v>U, remove e^(-nU/2), keep the remaining e^(-n(u+v)/2), and use e^(-2sv)<=1. Choosing U>2T absorbs every fixed polynomial n loss. Shortening the one entire summed kernel back to T gives precisely the desired O_T(e^(-Tn)). Exceptional finitely many derivative boundary polynomials are retained. Thus this is closure for the actual full sums, not only for any fixed finite number of shifts.

Third, the scalar core K(z)=sum z^n/Gamma(n+3/2)^2 has the exact double-beta representation of B2. The I0 complex Gaussian expansion on a closed right-half-plane sector contributes (2 sqrt(pi) lambda^(1/2))^(-1) e^(2lambda), and the two beta endpoint moments together contribute lambda^(-1). Thus K(z)=e^(2lambda)/(2 sqrt(pi) lambda^(3/2))(1+O(lambda^(-1))). Fixed Euler derivatives and analytic-sector Cauchy estimates are legitimate. For an actual scalar symbol with polynomial degree d and leading h, the kernel integral gains one inverse lambda; a sufficiently large FIXED cutoff makes its entire error exponentially smaller on the entire closed sector. The result is h lambda^(d-3/2)e^(2lambda)/(2 sqrt(pi)), with relative O(lambda^(-1)). Finite entries are included by the same cutoff error, not discarded.

Fourth, the full-Q Borel correction is genuinely an all-j estimate. The exact P_t formula B7 follows from finite divided differences and the beta integral. Cauchy on radius 2 bounds its compact j summands by j/4^j. On u>=1/2, the scaled derivative Borel formula and its FULL finite subtraction have at most geometric growth in j, so the weights 1/[4^j j!(j-1)!] sum normally. On u<=1/2 those two pieces must remain COMBINED. A fixed gamma<A0<2gamma gives the whole derivative bound C A0^(2j)exp(A0|x|), whose real Laplace integral has uniform margin b-A0 t/2>0. This proves a bounded remote contribution before summing all j.

The initially valid real-Laplace identity extends on the connected domain

    Re zeta>A0 t_max/2, |zeta|>gamma t_max.

It is connected: move a point horizontally right (positive real part makes its modulus increase), then vertically at sufficiently large real part. The domain contains b+iy. Operative S009/E4 supplies this precise domain; no assertion of convergence of the remote Laplace representation on the entire exterior disk is needed.

For the near endpoint the exact phase is y^(-1/2)f(x/y), with

    f'(v)/f(v)=-1/[2 sqrt(1+v^2)]-v/(1+v^2).

It decreases strictly and its negative derivative is bounded away from zero on [0,1]. Integrating the resulting exp(-c x/y^(3/2)) gives y^(3/2). For x>=y there is a fixed gap on the y^(-1/2) scale, absorbing polynomial losses. Positive radiation dilation only decreases the phase. All comparability constants are on FIXED compact parameter ranges; u near zero is handled separately as above. The spectral-Q scalar-kernel representation has the necessary e^s factor compensating l+1 versus l, and its cutoff multiplier has strictly smaller OUTPUT type. This makes all B9 errors bounded near b, with the actual finite eigenvalues included.

Fifth, the surviving normalization is not inferred from a logarithmic order. Direct double-factorial cancellation gives the dominant V_l^1 factor 128 a^4 l^10/[b^10 r(1-c)^2] relative to (b^4/r)^l/((2l+1)!!)^3. The exact L_l/Gamma conversion gives degree nine with coefficient 16 pi a^4/[b^10 r(1-c)^2]. Two derivatives divide by (n+3/2)^2(n+5/2)^2 and multiply by (b^4/(4r))^2, leaving degree five with coefficient pi a^4/[b^2 r^3(1-c)^2]. At b this is h=pi a^4/[b^5(1-c)^2]>0.

For T, the outer diagonal and first parity term, AFTER the exact angular conversion, are

    -2(1-c)/(cb) * (2n+1)/(2n+3)
                +8n/[b(2n+1)(2n+3)]+O(n^(-2)).

Their inverse-n coefficient is 2/(cb), not merely the coefficient of either term alone. The inner ratio is 2/(an)+O(n^(-2)). All later parity/angular terms have the stated summable high-degree ratios; the exact real-y recurrence supplies the needed differentiated estimate. The transported factor is alpha^(-3)(1+O(1/n)); its error multiplies an already inverse-n term. The degree-five W1 coefficient cancels and the degree-four coefficient is h*kappa, where

    kappa=2[-1/A_b+alpha^(-3)/A_a]/(1-c)<0.

Membership in the actual scalar class identifies these as true polynomial degrees. Both wall contributions remain in kappa.

Finally Psi1=M1+R1 is an exact subtraction identity with the FULL Q. The comparison remainders multiplying radiation have maximal comparison polynomial degree zero and radiation degree at most five, so their whole Borel bounds are O(H5). Full Q preserves this bound. The remaining inner (Q-D_alpha)L_a has degree-four radiation and one w, hence is O(y^(3/2)H_(4,1))=O(y^(1/2)H5). Thus the COMPLETE R1 is O(H5), where

    H5=y^(-1)|lambda|^(7/2) exp(2 Re lambda).

The degree-four W1 core with its w factor instead gives

    B M1=(h*kappa/(2 sqrt(pi))) delta^(-2)lambda^(7/2)
                                      exp(2lambda)(1+O(sqrt(y))),
    delta=iy, lambda=sqrt(-b^3/(4delta)), Re lambda>0.

The leading derivative sign is positive: lambda'=-lambda/(2delta), so applying -partial_delta to delta^(-1)lambda^(5/2)exp(2lambda) gives the displayed leading term. Its size is H5/y. Hence R1 is relatively O(y), and the scalar-sector error O(sqrt(y)) is the larger remaining error. This verifies that the asserted B17 refers to the whole Psi1, not solely to M1 or W1.

The historical radiation-head boundedness sentence is FALSE: B(w^M exp(bw))=M!/(zeta-b)^(M+1). It is explicitly rejected by the operative scope and E6. Each fixed such pole is nevertheless smaller than y^N exp(c/sqrt(y)) for every fixed N and c>0. It is absorbed by H5 and the stated endpoint gains. No repaired estimate relies on calling that pole bounded.

## 6. Full B17 transfers to the ACTUAL source on its original Borel domain

For H3 in (C), BH3 converges normally on every compact subset of zeta!=0 and is bounded on |zeta|>=b/2 by

    (2C/b) sum_n (2K/b)^n/(n!)^2 <= (2C/b) exp(2 sqrt(2K/b)).

For M7 set a_y=log(|b+iy|/b)=0.5 log(1+y^2/b^2), comparable to y^2. Absolute summation gives

    |BM7|<=C/|b+iy| sum_n (n+1)^d exp(K n^(1/7)-a_y n).

Split -a_y n into two halves. Maximization of Kx^(1/7)-a_y x/2 gives C_K a_y^(-1/6); the remaining geometric polynomial moment is O(a_y^(-d-1)). Therefore log max(1,|BM7|)=O(y^(-1/3)). This includes every unknown but finite actual-head constant and every fixed radiation-head pole.

By B17, Re(2lambda)=sqrt(b^3/(2y)), so

    log|BPsi1(b+iy)|=sqrt(b^3/(2y))+O(log(2/y)).

The positive y^(-1/2) exponent dominates every fixed constant times y^(-1/3). The error ratio in (C) tends to zero and BPsi_act/BPsi1 tends to one. All these Borel sums originally converge on |zeta|>b: the precise carrier estimates give type at most b for Psi1 and M7, and H3 has type zero. Since |b+iy|>b for every y!=0, linearity does not use analytic continuation across the type circle.

Let tau_act=limsup_n |n![w^n]Psi_act|^(1/n). The known upper is b. If tau_act<b, choose a radius between them; the Laurent series then converges normally in a neighborhood of the nonzero point b and is bounded there, contradicting the exterior lower. Thus tau_act=b. Exponential-series majorants give type<=tau_act; conversely Cauchy on R=n/A and log n!=n log n-n+O(log n) give tau_act<=A for every A above the type. Hence exact type is b. Since Psi_act is even, the same limsup occurs along even n. This is a limsup assertion, not a pointwise lower on each actual mismatch coefficient.

## 7. QTAIL necessity and its incompatible constant

The scalar basis is rho P_l'(t)exp(i phi). If its outgoing coefficient is a_l^sc+i s_l, the imaginary trace equations are y_l(a)a_l^sc+j_l(a)s_l=g_(a,l) and the analogous equation at b. All y_l(a) are nonzero by the explicit low recurrence and the high estimates. For l>=2, the determinant is nonzero: the positive shell ground state Z=-r j1(r) gives the nonnegative quadratic form with potential 2/r^2-1, and replacing 2 by l(l+1)>2 makes it strictly positive on nonzero H_0^1 functions. A zero determinant would yield a nonzero Dirichlet radial solution. Its derivative at a is -1/a by the Wronskian, so that possibility is a contradiction. Therefore

    s_l=dgamma_l/[j_l(b)-Q_l j_l(a)]

is the SAME s_l as in the official QTAIL statement. The l=1 resonance is separately compatible by flux and is a finite degree, not a missing high-tail divisor.

Assume the precise QTAIL summability for every integer weight. It implies |s_l h_l(a)|<=C_N l^(-N) for every N. The radial bounds give

    |j_l(b)-Q_l j_l(a)|<=C b^l/(2l+1)!!,
    |h_l(a)|>=(2l-1)!!/a^(l+1),

and hence

    |dgamma_l|<=C_N l^(-N) a^(l+1)b^l/
                                     [(2l-1)!!(2l+1)!!].       (D)

No lower bound on the denominator is needed for this necessary direction. The exact inverse double-factorial expression is

    4^l/[(2l+1) binom(2l,l)^2 (l!)^2]
        <=(2l+1)/[4^l(l!)^2],

using binom(2l,l)>=4^l/(2l+1). The Legendre integral bound and Cauchy on a unit circle imply |P_l'(z)|<=K_R^l for |z|<=R, where K_R=R+1+sqrt(1+(R+1)^2)=2R+O(1). An arbitrarily large weight in (D) absorbs 2l+1. Summing the entire odd series gives

    max_(|z|<=R)|Phi_odd(z)|<=C exp(2 sqrt((ab/4)K_R)).

Indeed sum X^l/(l!)^2<=exp(2 sqrt(X)), by the central-binomial upper bound or the nonnegative diagonal of the product of two exponential series. The finite degree-126 mismatch polynomial changes neither the limit divided by sqrt(R) nor the exponential type. Thus QTAIL forces

    limsup_R log max_(|w|=R)|Psi_act(w)|/sqrt(R)<=sqrt(2ab).

This is order at most 1/2 and type zero, contradicting Section 6. Equivalently, Cauchy with R proportional to n^2 makes the normalized coefficient roots tend to zero and the Borel transform bounded near b. This contradiction uses the selected ACTUAL source, not just a comparison or model.

## 8. Exact central/overflow identification and endpoints

Use ACTUAL Taylor coefficients u,v,d,t as in S014. For k=n+2j, q=k+2-m>=0 set

    J_r(m,q)=m(m-1)v_(r,m)d_(r,q)
                           -(q+2)(q+1)u_(r,q+2)t_(r,m-2).

Substitution into the complete Q formula gives S014 (25),(26), with j>=max(0,ceil((m-n-2)/2)) in the inner term. This is exactly the condition q>=0. For even n, the full coefficient is 2 sum_(m>=2)(-1)^m M_n(m). The outer summand ends at m=n+2; inner terms beyond that form the overflow.

The factorial/cubic bounds imply uniformly, including q=0,1 and m=k+2,

    k!|J_a(m,q)|<=C H^k binom(k+2,m)/(m!)^2.                (E)

For the first product, its ratio to this majorant is at most m(m-1)/[(k+2)(k+1)]. For the second, replacing (m-2)! by m! introduces at most [m(m-1)]^3/[(k+2)(k+1)], a polynomial in k absorbed by H^k with a larger constant for k=0. Thus there is no failure at a small q endpoint.

In the region m>n+2 use 1/(m!)^2<=1/((n+3)!)^2, sum the binomial factors by 2^(k+2), and then use (A). The remaining full radial sum is bounded by a constant multiple of

    sum_j [(2H)^2(1+alpha^2)/(4n+10)]^j/j!,

uniform in n. The overflow Taylor coefficient is at most C K^n/[n!((n+3)!)^2], hence is E_3. Dropping the overflow restriction in the same proof establishes absolute reindexing of ALL m,j. Therefore the central function differs from Psi_act by one uncarried E_3, has bounded Borel difference near b, and inherits exact type b. There is no second insertion of overflow into identity (C).

## 9. Counterattacks and limits that remain material

1. A single signed summand can never replace the full B17 proof. Here the cancellation of the degree-five scalar polynomial is explicit, and the full R1 estimate is separately compared with the remaining degree-four model after the Borel transform. No coefficient-sign argument for the full alternating central sum is used.
2. Generic order-three control of R1 would be insufficient. B16 uses its actual analytic scalar kernels and full-Q parameter estimate. R1 is not claimed to be E_7, and its bound is not inferred from a shared order alone.
3. E_5 times E_3 as entire functions is only controlled in E_3. The proof correctly uses this weaker class for H3. E_7 times an exponential has type b in general; the proof correctly retains its sharp carrier envelope for M7.
4. A finite radiation head can create an unbounded pole at b, while a finite spectral output polynomial is bounded in Borel coordinates near b. The operative proof and this composition distinguish them. The false historical wording remains false and preserved.
5. Endpoint type does not supply an endpoint coefficient constant. The exact mixed coefficient estimate is proved directly, as needed; a loose type argument with b+epsilon would not justify the exterior error comparison used here.
6. Finite spectral modes, all angular shells, all parity-tail terms and all radial j survive the exact identities. The infinite overflow has been bounded, not removed from the actual source. Its irrelevance is specific to the positive-type test, not to a hypothetical positive QTAIL proof.
7. The old N-dependent retained-path approximation is not an extra unresolved error in the fixed first-radiation identity. The existence of a sequence of approximants does not identify it with one entire function. Its separate theorem is not needed for this contradiction and was not freshly audited here.
8. The QTAIL implication is only necessity for a smooth common outgoing projected second derivative with this fixed first variation and affine incident path. No claim about QTAIL4, all first variations, arbitrary branches, either original inverse-obstacle alternative, or a physical equal-far-field pair follows from this audit.

## 10. Outcome

The two complete native reports use compatible objects and compatible proof boundaries. Their composition is not circular: the Borel report treats the explicit source directly; the composition report takes that full B17 as a mathematical hypothesis and independently connects it to the unchanged actual source. The complete candidate's scope expressly includes both arguments and the actual finite/infinite input dependencies in one fresh target. S019's word PROVISIONAL is the preserved author-source boundary, not an omitted hypothesis of the assembled M104 theorem.

Within the assigned analytic interface I found no new gap. This conclusion rests on the explicit reconstructions above, not on the reported correct status. The independent root's separate finite-certificate/antecedent and exact-moment reviews are still distinct evidence; this note does not upgrade its own reading or computation scope to encompass them. No arithmetic program was executed and no original/public/live file was modified.
