# Independent cross-check of the root multiplier candidate

Status: **AUDIT_FINDING_ONLY; ROOT CANDIDATE CROSSCHECK**. This is an independent author-side mathematical check, not a native fresh-verifier verdict, Lean result, endpoint argument or resolution of the original obstacle problem.

The audited source is the complete 4,967-byte ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md, SHA256 `a3a480d5ffa9fd82f09a7bc24f6b5f5bdb109d19165a0a6586dd848ddbebb94c`. The exact original obstacle problem and the completed native_actual_source/research/PROOF.md were read in full; their hashes are in exact_output.json. The latter was read for conventions and the stated upstream factorial premise, not reverified here. No live signed-transform work, native model, verifier or Lean process was used.

**Finding.** I find no error in the displayed triangular Newton formula, the uniform bound M/(5^j j!), the entire majorant CM exp(sigma|w|+sigma^2/5), or the appended factorial-Legendre/Taylor-norm identification. In fact the proof gives the stronger bounded-operator estimate

    ||T_q f||_sigma <= M exp(sigma^2/5) ||f||_sigma.        (A)

This is an estimate on the same Taylor weighted l1 space. It supplies a short, unambiguous uniqueness and approximation argument for the extension. The application-level qualifications are that the actual q sequence must be defined and bounded, and its proposed spectral input must satisfy the factorial premise (or the finite exponential-type condition proved sufficient below). Boundedness alone does not give sharp radial type contraction or nonlinear noncancellation. Section 7 independently checks a subsequent root-proposed extension: exponentially comparable multipliers do give an exact type contraction, but still no lower bound for a difference of two entire functions.

## 1. Exact finite formula, with an independent proof

Let P_l be the Legendre polynomial normalized by P_l(1)=1. Put

    S_l(w)=i^(-l)P_l(iw), lambda_l=l(l+1), l>=1,
    L=(1+w^2)d^2/dw^2+4w d/dw+2.

The Legendre differential equation, first under t=iw and then differentiated, gives L S_l'=lambda_l S_l'. The degree of S_l' is l-1 and its leading coefficient is nonzero. Consequently the polynomials S_l', l>=1, form a triangular basis of all polynomials. For any prescribed bounded complex sequence q_l, the rule T_q S_l'=q_l S_l' therefore defines one polynomial operator. Write M=sup_l|q_l|.

Fix n>=0, J=floor(n/2), and e_j=w^(n-2j), 0<=j<=J. Direct differentiation gives

    L e_j=d_j e_j+b_(j+1)e_(j+1),
    d_j=lambda_(n-2j+1),
    b_(j+1)=(n-2j)(n-2j-1),

where the final off-diagonal term is zero. In the ordered basis e_0,...,e_J this is a lower bidiagonal matrix A, with A_(j,j-1)=b_j. Its distinct eigenvalues are the d_j, and its eigenvectors are the corresponding S_(n-2j+1)'.

For every polynomial p and j>=0, the following matrix identity holds:

    (p(A))_(j,0)=(b_1 ... b_j) p[d_0,...,d_j].            (B)

The empty product is one. Here divided differences use distinct nodes and are defined by the Lagrange formula

    p[x_0,...,x_j]=sum_(h=0)^j p(x_h)/prod_(v!=h)(x_h-x_v).

For p=1, (B) is immediate. If it holds for p, matrix multiplication gives the j>=1 entry of A p(A) as

    (b_1 ... b_j) (d_j p[d_0,...,d_j]+p[d_0,...,d_(j-1)]).

This is (b_1 ... b_j)(xp)[d_0,...,d_j]. Indeed, inserting the Lagrange formula into (xp)-d_j p cancels the factor x_h-d_j for h<j, and the h=j term vanishes. The j=0 case is evaluation. Induction on monomials p(x)=x^m and linearity prove (B) for every polynomial, without any analytic interpolation assumption.

Choose p interpolating q_(n-2j+1) at the finitely many nodes d_j. Because A is diagonalized by the S_l' just specified, p(A)=T_q on this finite parity space. Its path product is n!/(n-2j)!. We obtain exactly

    T_q w^n=sum_(j=0)^floor(n/2) n!/(n-2j)!
           q[lambda_(n+1),lambda_(n-1),...,lambda_(n-2j+1)]
           w^(n-2j).                                    (C)

In particular no value q_0 is needed, and the last nodes are lambda_1 or lambda_2 according to parity. The cases n=0 and n=1 give q_1 and q_2 w as required.

## 2. Uniform divided-difference bound

For l>=1,

    lambda_(l+2)-lambda_l=4l+6>=10.

If the j+1 nodes in (C) are sorted monotonically, their pairwise differences satisfy |x_h-x_v|>=10|h-v|. Thus

    |prod_(v!=h)(x_h-x_v)|>=10^j h!(j-h)!.

The Lagrange formula, valid also for arbitrary complex q values, proves

    |q[x_0,...,x_j]|
       <= M/10^j sum_h 1/[h!(j-h)!]
       = M/(5^j j!).                                   (D)

The bound includes j=0. Its j=1 constant is attained by q_1=-1, q_3=1: q[lambda_3,lambda_1]=1/5 and T_q w^2=w^2+2/5. Hence replacing 5 by a larger uniform constant in this particular form would fail already at degree two.

## 3. Entire extension and its precise continuity meaning

Suppose f(w)=sum_(n>=0)a_n w^n and |a_n|<=C sigma^n/n! for some sigma>0. From (C),(D), the sum of absolute values of all terms is at most

    CM sum_(n>=0) sum_(j<=n/2)
         sigma^n |w|^(n-2j)/[(n-2j)!5^j j!]
      = CM sum_(h,j>=0) sigma^h|w|^h/h! * sigma^(2j)/(5^j j!)
      = CM exp(sigma|w|+sigma^2/5).                      (E)

The equality uses n=h+2j. This majorant is uniform on every compact disc, so the double series converges normally and defines an entire function. It also justifies every regrouping used to define the extension. The resulting function is independent of which admissible sigma,C were used, because its coefficients come from the same absolutely convergent sums.

For a precise Banach-space statement, define

    E_sigma={sum a_n w^n : ||f||_sigma=sum |a_n|n!/sigma^n<infinity}.

It is isometric to weighted l1 and hence complete. Taylor polynomials are dense. Also |f(w)|<=||f||_sigma exp(sigma|w|), so the coefficient sequence represents an entire function and norm convergence implies compact convergence.

For a monomial, (C),(D) give

    ||T_q w^n||_sigma
      <= M n!/sigma^n sum_(j<=n/2) sigma^(2j)/(5^j j!)
      <= M exp(sigma^2/5) n!/sigma^n.

Applying the triangle inequality to a polynomial and then completion proves (A). There is consequently a unique bounded extension E_sigma to E_sigma agreeing with T_q on polynomials. This extension agrees with the double series in (E). Extensions for different sigma agree on their common domains, either from the same absolute double series or from their common Taylor polynomials.

There is a minor terminology distinction, not an error in the source: the coefficient-supremum class |a_n|<=C sigma^n/n! is larger than E_sigma; polynomials need not be dense in its coefficient-supremum norm (e^(sigma w) is a simple example). Formula (E) nevertheless defines an explicit continuous extension from that class to compact convergence. The uniqueness-by-density argument above is specifically in E_sigma, exactly the l1 class used in the appended identification.

For completeness, every entire function of finite exponential type belongs to E_sigma for each sigma strictly larger than its type. Choose its type<tau<sigma_0<sigma. A global bound A exp(tau|w|) and Cauchy's estimate at radius n/tau give |a_n|<=A(e tau/n)^n for n>=1. The elementary factorial estimate n!<=C_0 sqrt(n)(n/e)^n yields |a_n|<=C_1 sigma_0^n/n!, since sqrt(n)(tau/sigma_0)^n is bounded. Summing (sigma_0/sigma)^n proves membership in E_sigma. The zero function and polynomials are included. In particular T_q does not increase finite exponential type. This is still not a contraction by a prescribed alpha<1.

## 4. Exact factorial-Legendre identification

The finite coefficient formula is

    S_l(w)=2^(-l) sum_(s=0)^floor(l/2)
       (2l-2s)!/[s!(l-s)!(l-2s)!] w^(l-2s).

All coefficients are nonnegative; the Legendre sign (-1)^s cancels i^(-2s). On differentiating, only s with l-2s-1>=0 survive. Their weighted Taylor-norm contributions are

    2^(-l) (2l-2s)!/[s!(l-s)!] sigma^(-(l-2s-1)).

The leading contribution s=0 equals (2l-1)!! sigma^(-(l-1)). The ratio of a general contribution to it is exactly

    sigma^(2s)/s! * l!/(l-s)! * (2l-2s)!/(2l)!
      = sigma^(2s)/s! prod_(v=0)^(s-1) 1/[2(2l-2v-1)]
      <= (sigma^2/2)^s/s!.

All displayed denominators are positive on the allowed index range. Consequently

    ||S_l'||_sigma
       <= (2l-1)!! sigma^(-(l-1)) exp(sigma^2/2).         (F)

Since (2l-1)!!=(2l)!/(2^l l!)<=2^l l!, if |g_l|<=C K^l/l! and sigma>2K, then

    sum_(l>=1)|g_l| ||S_l'||_sigma
       <= C sigma exp(sigma^2/2) sum_(l>=1)(2K/sigma)^l
       <infinity.                                      (G)

Thus f_N=sum_(l=1)^N g_l S_l' converges to f in E_sigma. The same estimate applies to q_l g_l. By (A), T_q f_N converges in E_sigma to T_q f. But each T_q f_N is exactly sum_(l=1)^N q_l g_l S_l'. Its independently absolutely convergent limit is the prescribed spectral multiplier. The two entire functions coincide. This proves the candidate's appended identification without an interchange left implicit.

## 5. Instantiation and convention boundary

In the completed actual-source proof, the entire angular quotient is g_r(t)/rho=sum_l g_(r,l)P_l'(t); g_r itself includes rho=sqrt(1-t^2). Under t=iw the relevant entire function is the analytically continued quotient, with coefficients

    (g_r/rho)(iw)=sum_l [i^(l-1)g_(r,l)] S_l'(w).

The phase i^(l-1) preserves the absolute factorial coefficient bound and commutes with diagonal multiplication by q_l. One must not silently call g_r, including its square-root factor, the entire input. The root candidate does not make that error, but this phase and quotient should be stated when it is attached to the physical-source conventions.

There is a direct sufficient route from the upstream factorial premise to the required quotient-coefficient premise, so it need not be taken on faith. For fixed derivative order d=0 or 2, the calculation leading to (F) also gives

    ||S_l^(d)||_sigma <= (2l-1)!! sigma^(-(l-d)) exp(sigma^2/2), l>=d,

with the harmless l=0 constant handled separately. The actual-source proof states factorial bounds for X_l and for the Legendre coefficients of B_r. Conditional on those upstream estimates, the series E_r=sum X_l P_l'' and B_r=sum b_l P_l are entire of finite exponential type after rotation. Coefficient conjugation preserves finite type. Products do too: if f belongs to E_s and h to E_t, then

    ||fh||_(s+t)<=||f||_s||h||_t,

because binom(m+n,m)s^m t^n/(s+t)^(m+n)<=1 in the Cauchy product. Therefore the actual-source formula (E_r* B_r-E_r B_r*)/(i A_r), with A_r nonzero, defines an entire function of finite exponential type in t. Here star means conjugating coefficients in t; after rotation it corresponds to coefficient conjugation combined with w to -w, which also preserves all the absolute norms.

To see that any entire F(t) of finite exponential type has factorial P_l' coefficients, use their weighted orthogonality:

    g_l=(2l+1)/(2l(l+1)) integral_(-1)^1 (1-t^2)F(t)P_l'(t) dt.

For some C,s>0, |[t^n]F|<=C s^n/n!. P_l' is orthogonal with weight 1-t^2 to every polynomial of degree<l-1. Subtract the Taylor polynomial of degree l-2 (empty for l=1). On [-1,1] the remainder is at most C e^s s^(l-1)/(l-1)!, while |P_l'|<=l(l+1)/2. The latter follows, for example, from P_l'=sum_(j=l-1,l-3,...) (2j+1)P_j and |P_j|<=1. Since integral(1-t^2)=4/3, we obtain

    |g_l|<=(2l+1)C e^s s^(l-1)/[3(l-1)!].              (H)

For every K>s the polynomial factor in l can be absorbed into (K/s)^l, giving |g_l|<=C_K K^l/l!. The resulting series converges to F: it converges normally by (F),(G); on the real interval its difference from F is orthogonal to every P_l', hence every polynomial. Polynomial density in the weighted L2 space makes that difference zero, and analytic continuation gives the entire equality.

This route verifies the spectral class implication under the actual-source proof's stated factorial estimates. It does not audit their infinite inverse, derivative tails, source provenance, or low-degree y_l denominators. For the actual q_l=y_l(b)/y_l(a), nonvanishing at every needed low degree remains a separate premise of boundedness; high-degree asymptotics plus a finite defined head suffice once that premise is supplied. No obstacle hypothesis is added here.

## 6. Actual exact computation and limitations

exact_check.py uses Python Fraction only. It constructs P_l by the three-term recurrence, rotates/differentiates them, and diagonalizes each monomial by exact triangular elimination. A separate construction uses barycentric divided differences. Across degrees 0 through 40 and 15 multiplier cases (constants, parity, alternating values within parity, five deterministic arbitrary rational sequences and six single-degree projections), all 615 full coefficient-vector comparisons agree. It also checks 6,615 rational divided-difference inequalities, 33,075 norm-term inequalities, 2,205 exact Legendre coefficient ratios and 205 finite norm sums. The j=1 sharp example is retained explicitly. Complex coefficients follow by linearity; the executable cases themselves are rational real cases.

Actual execution: tool chunk 6133f3, exit 0. Actual output readback: 7e7936, exit 0. No failures occurred in this bounded exact run. Exact code/output and source hashes are preserved, including the full rational sample vector rather than a floating residual. The finite checks are diagnostics; Sections 1-5 supply the general mathematical arguments.

The candidate needs no mathematical correction for the four assertions audited. The stronger estimate (A), the explicit phase/quotient identification, and the distinction between weighted l1 and coefficient-supremum continuity are useful presentation clarifications. Section 7 supplies an additional conditional sharp type law requested by the root after this original check. A noncancellation bound for the complete actual two-wall mismatch remains open. Neither original alternative A nor B is resolved.

## 7. Subsequent root-proposed exponential multiplier extension

Status: ROOT-PROPOSED-EXTENSION_CHECK, independently derived here after the preceding check. This was not an assumption of the original bounded-multiplier candidate, and is not a native verification result or a premise imported from the live signed-transform lane.

**Statement.** Let 0<alpha<1. Suppose q_l is a complex sequence with

    |q_l|<=M alpha^(l+1), l>=1.                          (I)

Then for every sigma>0 its polynomial multiplier extends uniquely to a bounded map

    T_q:E_sigma -> E_(alpha sigma),
    ||T_q f||_(alpha sigma)
       <=M alpha^2 exp(sigma^2/5)||f||_sigma.             (J)

For input coefficients |a_n|<=C sigma^n/n!, the stronger entire bound is

    |T_q f(w)|<=CM alpha^2 exp(sigma^2/5)
                                exp(alpha sigma|w|).   (K)

Consequently an entire input of exponential type tau<infinity has image of type at most alpha tau. Suppose in addition that for some L>=1 and m>0,

    |q_l|>=m alpha^(l+1), l>=L.                         (L)

For every input of positive finite exponential type tau, its image has exactly type alpha tau. Arbitrary zeros or values in the finitely many degrees l<L are allowed, subject to (I); in particular the lower bound is only a high-degree requirement. Conversely an assumed high-degree upper bound can be extended to (I) by enlarging M to cover finitely many defined head values.

**Proof of the upper bound.** In the nodes of (C), put h=n-2j. The smallest spectral index is h+1. By (I), the largest permissible magnitude among those node values is M alpha^(h+2). Applying precisely the same Lagrange argument as before gives

    |q[lambda_(n+1),...,lambda_(h+1)]|
       <=M alpha^(h+2)/(5^j j!).                       (M)

The absolute double sum for |a_n|<=C sigma^n/n! is therefore bounded by

    CM alpha^2 sum_(h,j>=0)
       (alpha sigma|w|)^h/h! * sigma^(2j)/(5^j j!),

which is (K). For the Taylor norm, divide the contribution of each output monomial by the input monomial weight n!/sigma^n. The resulting bound is

    M alpha^(n-2j+2) sigma^n /
                      [(alpha sigma)^(n-2j)5^j j!]
       =M alpha^2 sigma^(2j)/(5^j j!).

Its sum gives (J) for polynomials; completeness and density give the unique bounded extension. Letting sigma decrease to tau in (K), using the coefficient estimates from Section 3 for every sigma>tau, gives the type upper bound.

**Inverse estimate and exactness.** Define a polynomial multiplier r_l by r_l=0 for l<L and r_l=1/q_l for l>=L. It satisfies |r_l|<=m^(-1)alpha^(-(l+1)) for all l. In a node set from (C), the largest permissible magnitude is now at the largest index n+1, giving

    |r[lambda_(n+1),...,lambda_(n-2j+1)]|
       <=m^(-1)alpha^(-(n+2))/(5^j j!).                 (N)

The same absolute summation, or direct Taylor-norm calculation, yields

    T_r:E_eta -> E_(eta/alpha),
    ||T_r F||_(eta/alpha)
       <=m^(-1)alpha^(-2)
                    exp(eta^2/(5alpha^2))||F||_eta,     (O)

and type(T_r F)<=type(F)/alpha for finite-type F. This defines the inverse-side operator directly even though r is unbounded; no theorem limited to bounded multipliers is being applied to r.

Let H be the polynomial spectral projection onto span{S_1',...,S_(L-1)'}. On polynomials, T_r T_q=I-H, since r_l q_l is one in degrees l>=L and zero below. Both sides extend continuously E_sigma to E_sigma by (J),(O) (use eta=alpha sigma), so polynomial density proves the same identity on E_sigma. Also H has finite-dimensional polynomial range on E_sigma: its polynomial values lie in that fixed finite-dimensional subspace, which is closed, and its bounded extension follows from (A). If L=1, H=0 and T_r is a genuine two-sided inverse between E_sigma and E_(alpha sigma).

For a positive-type input f, subtracting the finite polynomial Hf does not change its exponential type: each of f and f-Hf is the other plus a type-zero polynomial, so the usual maximum-modulus triangle inequality gives equality of their positive types. Put F=T_q f. The upper bound already gives type(F)<=alpha tau. The identity f-Hf=T_r F and (O) give

    tau=type(f-Hf)<=type(F)/alpha.

Therefore type(F)=alpha tau. This argument also rules out a zero or type-zero image when tau>0. It requires no positivity or phase regularity of q_l, only the two magnitude bounds. It does not assert a nonzero limit on a particular complex ray, preservation of an indicator function, or a lower bound after subtraction from another function of the same type.

**Application scope.** A proved asymptotic q_l=alpha^(l+1)(1+O(1/l)) supplies (I),(L) after all finite head values are defined. Thus the actual Q_l asymptotic, if taken with its independently justified denominators and the entire quotient identification from Section 5, suffices for exact contraction of the ordinary exponential type of that quotient whenever its type is positive and finite. This does not prove the type of the actual quotient in the first place and does not exclude cancellation in g_b-T_Q g_a. In particular it is not the missing full-sum lower bound and does not decide QTAIL, QTAIL4 or either original obstacle alternative.

**Subsequent exact diagnostic.** decay_check.py checks the new bounds for alpha=1/3,2/3,4/5, degrees 0 through 24, and three amplitude patterns, including signed rational values. Its separate execution, tool chunk 15c091 exit 0, verifies 1,521 decay divided-difference bounds, 1,521 reciprocal bounds, 9,126 changed-norm term bounds and 225 exact inverse compositions. The initial exact_output.json is deliberately unchanged: its no-sharp-contraction scope describes the earlier bounded-multiplier check before this requested extension. Both original code/output and the new decay code/output are retained. Neither finite diagnostic is substituted for the infinite proof.
