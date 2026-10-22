# R2 continuation03 — exposed reconstruction of the whole simple-zero theorem

Complete candidate mathematical audit, not a native verdict. Same Stage08 and native sub25 home; no submission, descendant, computation or publication. B1 continuation02 is the exposed target, not an accepted premise. Its PROOF SHA256 is `b5a6e3036a30aaa7d0e399fcf64cf7b38c3ab77e359d739034b00dfd84f63f84`. All old bodies are preserved. The statement and complete proof include the explicit nonempty-zero premise needed by the singular all-degree class, with the distinct regular counterpart stated separately.

## 1. Exact starting equation and first independently reconstructed formulas

Let L>0, zeta=sqrt(3)/2, n in {3,6,9,...}, nu=n+3/2 and g_n=(n+1)(n+2)/(3 zeta). Let P,F,C,H be REAL C-infinity L-periodic functions, independent of n. The scalar family is

    L_n A=(P A')'+nu(2F A'+F'A)+(C+g_n H)A=0.          (R1)

For the singular global theorem we require P to have at least one zero and EVERY zero to be simple. The local theorem requires only a specified simple zero s_j. Nothing below applies a simple-zero classification at a multiple, flat or interval zero. The regular P-nowhere-zero case is separate.

In a signed arclength coordinate x=s-s_j choose delta>0 with P(s_j+x)=x p(x) and p smooth and nonzero on [-delta,delta]. Put

    b(x)=[P'+2nu F](s_j+x)/p(x),
    c(x)=[C+nu F'+g_n H](s_j+x)/p(x),
    rho=1-b(0)=-2nu F(s_j)/P'(s_j).

Division by p, not by P, gives the equation x A''+b A'+c A=0 INCLUDING x=0. With a_r=A^(r)(0)/r!, b_l=b^(l)(0)/l!, c_l=c^(l)(0)/l!, its exact Taylor row at x^(r-1), r>=1, is

    r(r-rho)a_r
      +sum_(l=1)^(r-1) b_l(r-l)a_(r-l)
      +sum_(l=0)^(r-1) c_l a_(r-1-l)=0.                (R2)

For rho=m a positive integer, set t_0=1 and determine t_r from (R2) for 1<=r<m using a_0=1. Then

    O_m=sum_(l=1)^(m-1)b_l(m-l)t_(m-l)
            +sum_(l=0)^(m-1)c_l t_(m-1-l),
    O_m a_0=0; a_m is FREE.                            (R3)

This obstruction uses the actual degree-dependent b,c, including nu F' and g_n H. For other rho, a_0 uniquely determines every Taylor coefficient. Smooth realization and no-flat uniqueness, rather than the formal recurrence alone, are required to identify these jets with two-sided germs.

For a prospective flat correction w of a jet realization with flat residual f, the exact system is

    v=(w,xw')^T,
    x v'=M(x)v+g(x),
    M=[[0,1],[-x c,1-b]], g=(0,-x f)^T.               (R4)

On 0<t<=x<delta a fundamental matrix U(x,t) satisfies ||U(x,t)||<=(x/t)^K for K>=sup||M|| in an induced matrix norm. Thus the candidate

    v(x)=integral_0^x U(x,t)g(t) dt/t                 (R5)

converges for flat g. On the negative side the correct reflected equation is t d[v(-t)]/dt=M(-t)v(-t)+g(-t), t>0. No sign or independent high-order parameter is discarded by this reflection.

## 2. Complete local statement, obstruction and constructive proof

**Local theorem.** For REAL smooth b,c on an open interval containing [-delta,delta], consider xA''+bA'+cA=0 on a neighborhood of 0, including 0. The map from two-sided C-infinity solution germs to their Taylor jets is a linear bijection onto the jets satisfying (R2). There is no nonzero flat solution on either closed half-neighborhood. Each one-sided C-infinity solution has a unique two-sided C-infinity continuation germ for these same coefficients. With rho=1-b(0):

- If rho is not a positive integer, a_0 is the sole free datum and the real germ dimension is one. A nonzero germ has A(0)!=0.
- If rho=m is a positive integer, (R3) is the only obstruction; a_m remains free. If O_m!=0, the dimension is one and every nonzero germ has exact order m at 0. If O_m=0, the dimension is two with coordinates (a_0,a_m).

This includes rho=0, negative integers and positive nonintegers without a convergent Frobenius assumption. The equation has been normalized by a nonvanishing smooth p, so it is equivalent to the original undivided equation at the simple zero.

**Necessity and formal classification.** The coefficient of x^(r-1) in xA'' is r(r-1)a_r. In bA' the l=0 term is b_0 r a_r and the other terms have 1<=l<=r-1. In cA the terms have 0<=l<=r-1. These are exactly (R2). This is an identity of derivatives at 0 for smooth functions; no Taylor series convergence is used. The only potentially zero diagonal for r>=1 is r=m=rho>0. Every lower row is uniquely solvable in terms of a_0. The missing row is precisely O_m a_0=0 and contains no a_m. All higher rows have nonzero diagonal, so no later obstruction appears.

For reference the first obstructions are

    O_1=c_0;
    O_2=c_1+(b_1+c_0)c_0;
    t_1=c_0/2, t_2=((b_1+c_0)t_1+c_1)/2,
    O_3=(2b_1+c_0)t_2+(b_2+c_1)t_1+c_2.               (R6)

Each row uses b,c for its own n and zero; these are not common coefficients across n. Formula (R6) agrees with B1 lines 126–134.

**Smooth realization of an arbitrary formal jet.** Fix a smooth cutoff chi supported in (-1,1), equal to one near 0. For each r choose 0<epsilon_r<min(delta/2,2^(-r)) and form

    A_0(x)=sum_(r>=0) a_r x^r chi(x/epsilon_r).

For r>=1 and 0<=h<=floor(r/2), Leibniz's rule gives

    ||d_x^h[a_r x^r chi(x/epsilon_r)]||_infinity
            <=D_(r,h)|a_r| epsilon_r^(r-h).

The finite set of these norms can all be made <=2^(-r) by reducing epsilon_r. Treat any finitely many small r separately. For a fixed derivative order h, the tail r>=2h converges uniformly with that derivative. The finitely many remaining terms are smooth. This proves C-infinity convergence on R and permits termwise evaluation of every derivative at 0. The r-th term equals a_r x^r near 0, so the Taylor coefficients of A_0 are precisely a_r. In particular, no analyticity and no growth bound on the prescribed jet are required. This supplies the Borel realization used here directly, with support inside the normalization neighborhood.

For a jet solving (R2), f=xA_0''+bA_0'+cA_0 is smooth and flat at 0. We correct this residual, not an arbitrary nonflat source.

**Regular evolution used in the flat correction.** On each closed interval [a,delta_0] with 0<a<delta_0<delta, M(x)/x is smooth and bounded. Successive substitution into

    U(x,t)=I_2+integral_t^x [M(s)/s]U(s,t) ds

gives the time-ordered integral series. In an induced operator norm, the h-th term for 0<t<=x<delta is at most [K log(x/t)]^h/h!, with K>=sup_(|s|<=delta)||M(s)||. The series converges uniformly on compact punctured triangles, solves the equation, and gives (R5)'s bound. Iterating the same integral equation on a difference proves uniqueness; composition gives U(x,t)U(t,a)=U(x,a), and solving backwards gives the inverse U(t,x). These elementary series arguments establish exactly the regular existence, uniqueness and invertibility used here and below. No singular initial-value theorem or unlisted Gronwall hypothesis is imported.

Since g=(0,-xf) is flat, for EVERY integer N>K there is C_N with |g(t)|<=C_N t^N on [0,delta_0]. Therefore

    |integral_0^x U(x,t)g(t)dt/t|
           <= C_N x^K integral_0^x t^(N-K-1)dt
           = C_N x^N/(N-K).                          (R7)

This proves absolute convergence and decay to arbitrary order. To justify differentiating, first use the evolution identity to write, for any fixed a in (0,x),

    v(x)=U(x,a)v(a)+integral_a^x U(x,t)g(t)dt/t.

All terms now have a regular positive lower endpoint. Differentiation gives xv'=Mv+g on (0,delta_0). Thus v is smooth away from 0 and is flat in value. To avoid a circular appeal to smooth flatness before extension, differentiate the punctured equation explicitly:

    v^(r+1)=sum_(h=0)^r binom(r,h)(M/x)^(h)v^(r-h)
                                  +(g/x)^(r).       (R8)

The h-th derivative of M/x is O(x^(-h-1)), while every derivative of g/x is flat (g was already smooth flat). Induction using (R7) proves that every punctured derivative v^(r) decays faster than every power. Extending each derivative by zero gives a smooth flat v at 0, by the elementary derivative-limit criterion. The first row of (R4) gives v_2=x v_1'; setting w=v_1 in the second row recovers xw''+bw'+cw=-f. This proves a flat correction on the right, including at 0.

For the left put t=-x and v_minus(t)=v(-t). Since x d_x v(x) becomes t d_t v_minus(t), the system is

    t v_minus'=M(-t)v_minus+g(-t), t>0.

The same proof, with the same boundedness on a possibly smaller neighborhood, gives a flat correction there. Both corrections and all their derivatives vanish at 0, hence glue with A_0 to a two-sided smooth solution with the requested jet. There is no relation to an extension of a physical PDE into material: this is an ODE on the exposed curve.

**Flat uniqueness and one-sided continuation.** If w is flat and homogeneous on the right, v=(w,xw') is flat and v(x)=U(x,t)v(t). For fixed x>0 and N>K, the bound gives |v(x)|<=C_N x^K t^(N-K), which tends to zero as t decreases to zero. Thus v=0. The reflected argument proves the left statement. Consequently solutions with the same full jet coincide on each side. Two-sided existence then extends a given one-sided smooth solution uniquely, because its jet satisfies (R2) and their difference on that side is flat.

This also proves that the jet-to-germ map is linear; no linearity of the chosen cutoff construction has to be assumed. In the resonant case canonical basis germs can be normalized by (a_0,a_m)=(1,0),(0,1), and the latter is x^m h(x) with h smooth, h(0)=1. An obstructed resonant germ uses only a_m=1. For m>=2, the data A(0)=A'(0)=0 do NOT determine a solution. Nevertheless the high coefficient a_m is a single signed-coordinate datum across both sides. In the reflected positive coordinate t=-x it becomes (-1)^m a_m; independently choosing two multiples of |x|^m would generally destroy smoothness. These statements verify B1 lines 140–175 with the derivative induction (R8) made explicit.

## 3. Every zero, every interval, and finite cyclic matching

Assume now Z(P) is nonempty and EVERY zero is simple. Compactness and Rolle's theorem imply there are finitely many: an accumulating sequence of zeros would yield P=P'=0 at its limit. Each simple zero changes sign, so their number J is even and J>=2. Order lifts s_1<...<s_J<s_1+L and identify j+J with j after adding L. Fix n; no uniform radius as n tends to infinity is required.

Let d_j be the local germ dimension from section 2. Choose its canonical basis a_(j,h), h=1,...,d_j, and disjoint closed neighborhoods [s_j-epsilon_j,s_j+epsilon_j] strictly inside their solution domains. Define real matrices

    E_j^± = [(a_(j,h),a_(j,h)')^T(s_j±epsilon_j)]_h,
          size 2 by d_j.                              (R9)

They have full column rank. A linear combination with zero value AND derivative at a punctured endpoint vanishes on that punctured side by regular uniqueness. Its complete zero jet at s_j and flat uniqueness then force the whole germ to vanish. Independence of the canonical jet data gives zero coefficients. This argument retains the high resonant datum even when both low values vanish at s_j.

On each closed complementary interval [s_j+epsilon_j,s_(j+1)-epsilon_(j+1)] use the regular state equation

    X'=K_n X,
    K_n=[[0,1],[-(C+nu F'+g_n H)/P,-(P'+2nu F)/P]],
    X=(A,A')^T,

and denote its invertible transfer by T_j. For the wrap interval use periodic lifts. Define B_n on the direct sum of the R^d_j by the J two-component rows

    (B_n c)_j=E_(j+1)^- c_(j+1)-T_j E_j^+ c_j.       (R10)

Then

    ker_R B_n is linearly isomorphic to
    K_n^sm={A in C-infinity(R/LZ;R): L_n A=0},
    dim K_n^sm=nullity B_n<=min_j d_j<=2.             (R11)

To construct the map, use c_j for the local germs and propagate their right endpoint states on the intervening regular intervals. Equation (R10) matches BOTH state entries to the next germ. Regular uniqueness on neighborhoods of those endpoints makes the functions and every derivative agree. The final row enforces the periodic seam. Conversely any global solution determines unique local germ coordinates and obeys every row. A solution vanishing in one germ vanishes successively around the circle; restriction to that germ is injective, proving the dimension bound. Changing basis multiplies columns by invertible block matrices. Changing the punctured endpoints composes regular transfers. Thus nullity is intrinsic, even though the displayed matrices depend on these choices.

The total leading container is the extended nonnegative integer

    D_lead=sum_(n in 3N) dim_R K_n^sm
          =sum_(n in 3N) nullity_R B_n.                (R12)

This may be infinite. It counts necessary leading ODE origins before any later forced wall equation is imposed. It neither asserts their physical realization nor bounds this sum by one when each individual summand is at most one. If Z(P) is empty, use regular monodromy separately as in section 7; neither min over an empty set in (R11) nor the empty B_n represents that case.

## 4. Resonant passage determinant, orientation and exact principal value

Suppose, for this fixed n, EVERY d_j=2. Equivalently every rho_j=m_j is a positive integer and every obstruction O_(m_j) is zero. Only in this case do the local matrices E_j^± define invertible full-state passages

    S_j=E_j^+(E_j^-)^(-1).

Starting just to the right of s_1, go through T_1,S_2,T_2,...,T_J,S_1 in order; in matrix notation

    M_n=S_1 T_J S_J T_(J-1) ... S_2 T_1.

This is the smooth-passage monodromy and K_n^sm corresponds to ker(M_n-I_2). With a d_j=1 the full-state S_j is not available; (R10), not an inverse of a rectangular matrix, remains the exact description.

For the canonical two-germ basis u,v at a zero with exponent m, v=x^m h with h smooth and h(0)=1, u(0)=1. Its Wronskian has the exact factorization

    W=u v'-u'v=x^(m-1) w_0(x),
    w_0=m u h+x(u h'-u'h), w_0(0)=m>0.                (R13)

After shrinking the neighborhood, w_0 stays positive. Off 0 Abel's identity, obtained directly by differentiating u v'-u'v and substituting the equation, is

    W'=-a(x)W,
    a=(P'+2nu F)/P=b(x)/x=(1-m)/x+a_reg(x),
    a_reg=(b(x)-b(0))/x smooth.

It follows that w_0'/w_0=-a_reg on both sides; both sides extend smoothly and the same identity holds through 0. Therefore the EXACT determinant for a symmetric signed-coordinate passage is

    det S_j=W(epsilon_j)/W(-epsilon_j)
      =(-1)^(m_j-1) exp[-integral_(-epsilon_j)^(epsilon_j)
                           (a-(1-m_j)/x) dx].         (R14)

There is no untracked limiting O(epsilon) factor. For a regular transfer, direct Wronskian differentiation gives det T_j=exp(-integral a ds)>0. Multiplying the determinants in the stated order yields

    det M_n=(-1)^(sum_j(m_j-1))
                     exp[-PV integral_0^L a(s) ds].

Here the principal value means deleting (s_j-eta_j,s_j+eta_j) at EVERY zero with each eta_j tending to zero symmetrically in the SAME arclength coordinate. The limits can be independent: after subtracting the finitely many simple-pole terms each remaining integrand is smooth. The regularized integral equals the complementary-interval integrals plus the smooth integrals in (R14).

For explicit identification, each F/P has the expansion

    F/P=[F(s_j)/P'(s_j)]/x + smooth function.

Also PV integral P'/P=0. Indeed its integral on the cut circle is the sum of log|P(s_j-eta_j)|-log|P(s_j+eta_j)|. Every term tends to zero since P(s_j±eta_j)=±P'(s_j)eta_j+O(eta_j^2). Consequently

    I_PV=PV integral_0^L F/P,
    det M_n=(-1)^(sum_j(m_j-1)) exp(-2nu I_PV).        (R15)

This verifies B1 lines 228–249, including the resonance sign. Changing a base point conjugates the smooth-passage monodromy, so its determinant and fixed-space dimension are unchanged. Asymmetric cutoffs without correction would add residue-weighted logarithms; they are not the PV convention in (R15). A regular gauge exp(nu integral F/P) is NOT a smooth global gauge across these zeros.

If a periodic kernel has real dimension two, every d_j must be two and its monodromy must equal I_2. Thus each obstruction vanishes, sum_j(m_j-1) is even and I_PV=0. Conversely d_j=2 at every zero together with M_n=I_2 gives dimension two. Even parity and I_PV=0 only give det M_n=1; they do not give M_n=I_2. If parity is odd or I_PV!=0, the fixed-space dimension is at most one. This is strictly a statement about THIS n, not (R12)'s total.

## 5. Signed energy and the complete all-degree singular classification

On each component I of the complement of Z(P), let sigma=sign P be its constant sign. For a smooth periodic real or complex A solving (R1), multiply by sigma conjugate(A), take real parts, and integrate up to the endpoints. The P-term is

    Re integral_I sigma conjugate(A)(P A')'
       =[sigma P Re(conjugate(A)A')]_(partial I)
                                      -integral_I |P||A'|^2.

The endpoint expression vanishes at each zero because A,A' are bounded and P=0. The COMPLETE drift, including its F' term, satisfies

    Re[conjugate(A)(2F A'+F'A)]=(F|A|^2)'.

The sum of its signed endpoint expressions at s_j is

    nu(sigma(s_j^-)-sigma(s_j^+)) F(s_j)|A(s_j)|^2
      =-2nu sign(P'(s_j))F(s_j)|A(s_j)|^2.

Thus the exact identity is

    integral_0^L |P||A'|^2
      =integral_0^L sigma(C+g_n H)|A|^2
                +sum_j |P'(s_j)|rho_(n,j)|A(s_j)|^2.  (R16)

All integrals are ordinary integrals, with arbitrary zero-set values for sigma irrelevant. No principal value is used here; A is smooth and there are finitely many zeros. In contrast to the determinant computation, there is no division by P. Formula (R16) verifies the sign and EVERY point contribution in B1 lines 260–270.

**Singular all-degree theorem.** Assume the nonempty simple zero set of section 3, the point and bulk inequalities

    sigma H<=0,
    sigma(C+g_3 H)<=0 on every regular interval,
    F(s_j)/P'(s_j)>=0 for each zero,                  (R17)

and (F,C,H) not identically (0,0,0). Then D_lead<=1. More precisely,

    D_lead=1 iff F=0, C=-g_3 H, H not identically 0;
    in that case K_3^sm=R (constants),
    K_n^sm=0 for every n>3 in 3N.
    In all other cases under (R17), D_lead=0.          (R18)

The iff is within the displayed hypotheses, including both signed bulk conditions. It is not an assertion that an original physical pair realizes such coefficients.

**Proof across all degrees.** Since g_n increases strictly in n and g_n>=g_3,

    sigma(C+g_n H)=sigma(C+g_3 H)+(g_n-g_3)sigma H<=0.

The point inequality gives rho_(n,j)<=0. Every right-hand term in (R16) is nonpositive whereas its left side is nonnegative. Equality forces A'=0 on every regular interval. Continuity at every zero makes A one common constant a.

If C+g_3H is not identically zero, its signed value is negative on some open regular subinterval: a continuous nonzero function cannot be supported only at the finitely many zeros. The same negative contribution persists for each n>=3, so a=0 at every degree.

If C+g_3H=0 and H is not identically zero, the identical argument with (g_n-g_3)sigma H kills every n>3. For n=3, a nonzero constant makes the sum of the nonpositive point terms zero, so F(s_j)=0 for every j. The undivided equation reduces to nu_3 F'a=0; hence F is constant. Because at least one s_j exists, that constant is zero. Conversely when F=0 and C=-g_3H, constants do solve L_3 A=(P A')'=0, and the energy argument proves they are its complete smooth periodic kernel.

Finally if C=H=0, a nonzero constant again requires F'=0 and F(s_j)=0, so F=0. This is the excluded completely degenerate triple. If it were included, constants solve every degree and D_lead is infinite. Indeed integrating (P A')'=0 and evaluating P A' at a zero shows the kernel is exactly the constants in that degenerate singular case. This proves (R18).

**The one necessary scope repair to B1.** Its lines 272–290 and 294–309 must explicitly retain Z(P)!=empty. B1 line 283 uses this condition, while its line 179 also mentions the separate J=0 branch. Without the condition, the scalar choice P=1, F=f0!=0 constant, C=H=0 satisfies the listed signs vacuously at the zeros, yet every n has a nonzero constant solution. This is solely a check of the theorem's quantifiers, not a physical construction. The local passage, determinant and intended singular proof are unchanged by making the premise explicit.

## 6. Exact obstruction filter for positive point terms

Keep Z(P) nonempty with all zeros simple and only the TWO bulk inequalities of (R17). Define

    B_bad={n in 3N: some zero has rho_(n,j)>0 and
           [rho_(n,j) is not integral OR
            (rho_(n,j)=m>0 and O_m=0)]}.

The obstruction is evaluated only in the integral alternative. For n outside B_bad, every positive rho is an obstructed positive integral resonance. Section 2 then forces A(s_j)=0, so its positive term in (R16) is exactly zero. All other point terms are nonpositive. The same energy proof makes A constant.

If a positive rho exists, its forced endpoint zero makes this constant zero. If a negative rho exists, its strictly negative coefficient in (R16) does the same. If all residues vanish, F vanishes at every zero. A nonzero constant would force the nonpositive bulk integral to be zero, hence C+g_nH=0 everywhere, and the full equation would then force F'=0. Since the zero set is nonempty, F would be identically zero. Therefore, under the two bulk signs and F not identically zero,

    K_n^sm=0 for every n outside B_bad,
    D_lead=sum_(n in B_bad) nullity B_n.               (R19)

This verifies B1 lines 292–311 with the same explicit nonempty-zero premise. If B_bad is finite, (R19) gives a finite family of the exact cyclic matrices. If its total nullity is <=1 the physical consumer below applies. Finiteness is an EXTRA hypothesis, not a consequence of simple zeros or of topology. If the set is infinite, (R19) is still an identity of possibly infinite sums but no finite reduction has been earned.

The exclusion outside B_bad uses the value zero forced by a NONZERO obstruction. An unobstructed positive integral resonance has a nonzero-value branch as well as the high-order branch; a positive noninteger rho also has its unique nonzero-value smooth branch. Their surviving +|P'|rho|A(s_j)|^2 terms cannot be discarded. Negative and zero exponents have already been included in the local theorem. The all-zero matrices can impose further restrictions but no unsupplied source estimate follows from them alone.

## 7. Correct regular counterparts and the balanced Floquet bound

Assume throughout this section P is NOWHERE zero on the circle. It has one fixed sign, which need not be positive. Its ordinary companion monodromy M_n^A is defined at a regular base point. Abel's formula gives

    det M_n^A=exp(-2nu I), I=integral_0^L F/P.

There is no parity factor because there is no singular passage; all endpoint conditions below are ordinary ones. Set

    phi(s)=integral_0^s F/P,
    y=sqrt(|P|)exp(nu phi)A,
    Q=C/P-F^2/(4P^2)-P''/(2P)+P'^2/(4P^2),
    W=H/P-3zeta F^2/P^2,
    V_n=Q+g_n W.                                    (R20)

Writing A=exp(-nu phi)b and differentiating twice cancels the nu F' term and the cross term nu FP'/P exactly, giving

    (P b')'+[C+g_nH-nu^2 F^2/P]b=0.

The further change y=sqrt(|P|)b gives y''+V_n y=0 because nu^2=3zeta g_n+1/4. Let G(s)=sqrt(|P|)exp(nu phi) and chi_n=P'/(2P)+nu F/P. Then

    (y,y')^T=G(s)[[1,0],[chi_n(s),1]](A,A')^T.

The function chi_n is periodic while G(L)=exp(nu I)G(0). Consequently periodicity of BOTH A and A' is equivalent to

    (y,y')(L)=mu_n(y,y')(0), mu_n=exp(nu I)>0.         (R21)

This is a real positive multiplier, not a unit-modulus phase. Let H_n be the REAL Hill monodromy for y''+V_n y=0. Its determinant is one. For I!=0 the two numbers mu_n and mu_n^(-1) are distinct. A nonzero periodic A exists iff

    tr H_n=mu_n+mu_n^(-1)=2cosh(nu I),                (R22)

and its real kernel then has dimension one. For I=0, (R21) is genuinely periodic; trace H_n=2 alone does not distinguish a one- from a two-dimensional periodic kernel. The criterion there is dim ker(H_n-I_2), with the older I=0 subclass arguments retained by identity in R2 continuation02. No positive-potential nonzero-drift argument below claims an I=0 degree cutoff.

**Balanced-energy improvement, restated with exact endpoints.** Let g_*=g_3=20/(3zeta), Q_-=max(-Q,0), and suppose

    D0=W-Q_-/g_*>0 everywhere,
    Vstar=integral_0^L (|W'|+|Q'|/g_*)/D0.             (R23)

Then V_n>0 and

    |V_n'|/V_n=|W'+Q'/g_n|/(W+Q/g_n)
                     <=(|W'|+|Q'|/g_*)/D0.

No derivative of Q_- is taken. For any nonzero complex solution define

    E=|y'|^2+V_n|y|^2>0,
    Ehat=E/sqrt(V_n)>0.

Using y''=-V_n y, direct differentiation gives

    E'=V_n'|y|^2,
    (log Ehat)'=(V_n'/(2V_n))
                  (V_n|y|^2-|y'|^2)/(V_n|y|^2+|y'|^2).

Because V_n is periodic and both data in (R21) have the SAME multiplier,

    Ehat(L)=exp(2nu I)Ehat(0).

Integration and the ratio bound <=1 give the sharper necessary inequality

    4nu |I|<=integral_0^L |V_n'|/V_n<=Vstar.           (R24)

For I!=0, writing n=3ell, the complete finite candidate count is

    N_bal=max(0,floor(Vstar/(12|I|)-1/2)),
    D_lead=sum_(ell=1)^N_bal
                  1_{tr H_(3ell)=2cosh((3ell+3/2)I)}. (R25)

Thus Vstar<18|I| removes every degree, and Vstar<30|I| leaves at most n=3 and gives D_lead<=1. Equality at either threshold has not been removed by this estimate. The floor formula includes equality in (R24).

B1 lines 61–92 used E instead of Ehat and correctly obtained 2nu|I|<=Vstar, candidate count max(0,floor(Vstar/(6|I|)-1/2)) and the sufficient total-dimension threshold Vstar<15|I|. These are valid weaker statements. The replacement by (R24)–(R25) is a strengthening already derived in R2 continuation02, not a correction of an erroneous sign or endpoint. In particular a dimension bound of one for each n is combined with an actual finite degree cutoff before drawing a two-phase conclusion.

**The regular signed-energy counterpart.** There is also a direct regular analogue of (R16). With sigma=sign P constant, all periodic drift endpoints cancel and

    integral |P||A'|^2=integral sigma(C+g_nH)|A|^2.    (R26)

Under the two bulk signs sigma H<=0 and sigma(C+g_3H)<=0, every periodic solution is constant. Its nonzero existence forces C+g_nH=0 from the integral and F'=0 from the FULL equation. Accordingly:

- If C+g_3H is not identically zero, every kernel is zero.
- If C=-g_3H and H is not identically zero, only n=3 can survive; it has the one-dimensional constant kernel exactly when F is constant (not necessarily zero).
- If C=H=0, every degree has the constant kernel when F is constant; otherwise every kernel is zero.

These assertions include completeness of the kernels by (R26). This is the exact repair if one wishes to state a regular counterpart of B1's singular signed class: “F constant” cannot be replaced by “F=0” without a zero point. The nondegeneracy (F,C,H)!=(0,0,0) alone cannot eliminate the last regular case. These signed bulk hypotheses also imply W<=0 and hence cannot satisfy the different positive-potential hypothesis D0>0; the two criteria are distinct sufficient classes of the same equation, not interchangeable estimates.

The regular formulas reduce the determinant convention to the empty-passage case (positive determinant and ordinary I). At actual simple zeros, the gauge in (R20) is generally singular and its Hill energy need not exist through the zero. In particular (R24) is NOT asserted with I replaced by I_PV. The applicable objects there remain (R10), (R15) and the undivided energy (R16).

## 8. Exact original geometry entrance, inherited by identity

Fix k>0 and d in S^2 BEFORE choosing the two obstacles, with the sole incident wave p(z)=exp(ik d dot z), coefficient one. Each D_j is a nonempty bounded open set with complete smooth one-sided embedded boundary Gamma_j and connected own exterior G_j=R^3 minus closure(D_j). Its actual sound-soft response U_j=p+s_j solves (Delta+k^2)U_j=0 on ALL of G_j, U_j=0 on ALL of Gamma_j, with s_j outgoing and the FF4 normalization s_j(r theta)=exp(ikr)F_j(theta)/(4pi r)+O(r^(-2)). CB further requires each material path connected and complete boundary connected, but those conditions alone imply none of the coefficient signs below.

Let E be the unbounded component of G_1 intersect G_2. Suppose Gamma_1 intersect Gamma_2 intersect boundary(E) contains an entire smooth embedded closed transverse curve gamma(s), s modulo L, parametrized by arclength, and its actual common-fluid angle is the constant alpha in {pi/3,2pi/3}. This is an explicit subclass entrance, not an assertion covering every original CB pair.

Use the periodic wall-normal frame in B1 continuation01 lines 5–11: with original exterior normals nu_1,nu_2 on the curve, e_2=nu_1 and e_1=(nu_2+cos(alpha)nu_1)/sin(alpha). Write gamma''=kappa_1e_1+kappa_2e_2 and e_1'=-kappa_1 gamma'+tau e_2, e_2'=-kappa_2 gamma'-tau e_1. The two ORIGINAL wall graphs in gamma(s)+X e_1+Y e_2 are

    (X,Y)=t v_i+f_i(s,t)w_i,
    v_1=(1,0), v_2=(cos alpha,sin alpha),
    w_1=(0,1), w_2=(-sin alpha,cos alpha),
    f_i=b_i t^2+c_i t^3+d_i t^4+O(t^5).

These are the actual smooth graphs for their given sides; their exterior normals at the curve are w_1 and -w_2. The frame is defined even at zeros of curvature. Its tau is wall-frame twist, not a presumed nonzero Frenet torsion. With zeta=sin alpha, epsilon=cos(3alpha), the full previously reconstructed coefficients are

    K=-kappa_1-2epsilon zeta kappa_2,
    T=kappa_2-2epsilon zeta kappa_1,
    delta=2(b_2-epsilon b_1)/zeta, e=b_1+epsilon b_2,
    r_1=(b_1 cos alpha-b_2)/zeta,
    r_2=(b_1-b_2 cos alpha)/zeta,
    Lambda=24[(d_2-epsilon d_1)-(c_2 r_2-epsilon c_1 r_1)
                                      -(b_2^3-epsilon b_1^3)],
    P=K-delta,
    F=delta'+tau(3T-8e),
    H=Lambda+3zeta[8tau e'-(K+delta)tau^2],
    C=(|kappa|^2 P+P''-delta'')/4-k^2 delta
                 -tau'T/4+4tau e'+(delta-9K/4)tau^2.    (R27)

The complete degree-n+3 wall/PDE calculation yielding (R1) from (R27) is inherited as a candidate from R2 continuation02 PROOF sections 1–5, SHA256 `bc024a399b4077c11fa06ccaf2632a71e38b6435343ba6f9021c22f1e877bfbb`, with its complete REVIEW and SOURCE_LEDGER. That derivation checked B1 continuation01 PROOF SHA256 `a64d0f854ad04bc524b1f23b93e3a73868d9032e7ab1c19103dc4df8ea4f0425`. Both identities were checked again as file metadata in this continuation. The full curved coefficient algebra is NOT redone here and is NOT labelled a native accepted fact. Native f240adcc527d81d1 was freshly obtained; its accepted necessary equation is only the planar specialization and is not relabelled as a twisted theorem.

For clarity about the leading-jet entrance, put h=1-kappa_1X-kappa_2Y>0 in a small tube and conjugate the actual one-sided jets by W=h^(1/2)U. This is a smooth real nonvanishing multiplication. If W_n is the first normal Taylor section not identically zero along the loop, the least-degree PDE gives Delta_perp W_n=0 and the actual wall identities give zero traces on the two tangent rays. A homogeneous real harmonic polynomial of degree n has the form a_C Re(X+iY)^n+a_H Im(X+iY)^n. The first ray forces a_C=0, and the second forces sin(n alpha)=0. The zero wall excludes n=0, so n lies in 3N and W_n=A(s)Im(X+iY)^n. Each newly leading REAL field obeys (R1) with its OWN n by the inherited full calculation. No amplitude at a later degree of an unchanged field is declared homogeneous by this argument.

## 9. Full physical two-phase filtration, including finite boundary order

The PDE inputs in this section are the precise standard specializations printed in the freshly obtained native f240 proof sections 1–2. They are: exterior outgoing Rellich uniqueness outside a containing ball (CWGLS2012, Lemmas 2.5 and 2.7); analyticity/continuation of harmonic functions, hence real Helmholtz fields by the lift exp(kt)u (Hunter, Chapter 2, Theorem 2.10 and Corollary 2.11); and smooth up-to-boundary regularity of an already existing weak homogeneous-Dirichlet solution on a smooth domain (Hunter, Chapter 4, Theorems 4.28 and 4.31). The last estimate includes an L2 term. Truncate the own exterior outside a large sphere, subtract a smooth lift of that artificial outer trace, and bootstrap -Delta u=k^2u plus smooth terms. This uses no inverse at a material eigenvalue and imposes no nonresonance. The exact primary identifiers and inherited reading scope are in SOURCE_LEDGER.md; no new external theorem is needed for sections 1–7's ODE proof.

**Common jets on the actual exposed curve.** If the complete far fields agree, s_1-s_2=O(r^(-2)) and is outgoing outside a containing ball. Its sphere integral of absolute square tends to zero. Rellich gives U_1=U_2 there; interior continuation gives equality throughout E. Near a transverse point of the curve, the two smooth wall defining functions are independent coordinates. In a sufficiently small chart, their two exterior inequalities form one connected local quadrant. Exposure puts points of E in that quadrant, so the whole connected quadrant lies in E. Smoothness from each OWN exterior identifies every derivative limit at the curve, giving a common one-sided full jet satisfying both ORIGINAL zero-wall identities. This argument makes no assertion of equality in a hidden common-fluid component. A smooth extension used to name Taylor coefficients is not an extension of the Helmholtz PDE through material.

**Why every real phase is nonzero.** For each constant real theta and each own field,

    Im(exp(-i theta)U_j(r d))=sin(kr-theta)+O(r^(-1)).  (R28)

Along an unbounded sequence the sine is one, so this real solution is not zero. Every nontrivial constant real combination of Re U_j and Im U_j is a nonzero real multiple of such a projection. The own exterior is connected, so interior continuation makes this projection nonzero on every fluid open subset. This uses the coefficient-one plane already prescribed, not two physical illuminations.

**Finite boundary order, with its complete graph-domain mechanism.** We reproduce the carrying argument, whose hypotheses have no planarity requirement. Let v be a real harmonic function in a smooth one-sided graph domain Omega={z_N>f(z')} near 0, smooth to the graph, zero there, and nonzero on every interior open subset. Normalize f(0)=Df(0)=0 and choose M bounding |D^2f|. For an interior center y and radius t whose ball stays in the coordinate neighborhood, set Z=z-y and w=t^2-|Z|^2 on Omega intersect B_t(y). Define

    H_y(t)=integral v^2 w,
    I_y(t)=integral |grad v|^2 w^2,
    J_y(t)=integral (Z dot grad v)^2 w.

The zero graph trace and the vanishing spherical weights give, by divergence integration,

    I_y=4 integral v(Z dot grad v)w,
    t H_y'=(N+2)H_y+I_y/2,
    t I_y'=(N+2)I_y+8J_y+B_y,
    B_y=integral_(graph intersect B_t(y))
                         (Z dot nu)|grad v|^2 w^2.    (R29)

For the first identity integrate div(v grad v w^2); for the second integrate div(Z v^2w). For the last use the vector field |grad v|^2 Z-2(Z dot grad v)grad v. Its divergence is (N-2)|grad v|^2 and its outward graph trace is -(Z dot nu)|grad v|^2 because the boundary gradient is normal. After integrating against w^2 this gives exactly the PLUS sign of B_y in (R29). Cauchy--Schwarz gives I_y^2<=16H_yJ_y, and therefore

    (I_y/H_y)'=(8J_y+B_y)/(tH_y)-I_y^2/(2tH_y^2)>=0

whenever Z dot nu>=0. Positivity of H_y follows from the nonzero-on-open-set hypothesis. It follows from the second identity in (R29) that log H_y is convex in log t.

Choose a fixed A0>M+1. For small r set a0=A0 r^2 and y=a0 e_N, an interior point. At graph points in B_r(0),

    (z-y) dot nu=[z' dot Df-f+a0]/sqrt(1+|Df|^2)>=0,

because |z' dot Df-f|<=M|z'|^2/2. Put G(r)=integral_(Omega intersect B_r(0)) v^2(r^2-|z|^2). The elementary positive-weight comparison

    (t^2-|z-y|^2)_+<=((t+a0)^2-|z|^2)_+

and its version with the two centers interchanged yield

    H_y(t_1)<=G(r/4), H_y(t_2)>=G(r/2), H_y(t_3)<=G(r),
    t_1=r/4-a0, t_2=r/2+a0, t_3=r-a0.

For sufficiently small r these are positive and ordered, and every ball up to t_3 lies in B_r(0), where the graph boundary term is nonnegative. Logarithmic convexity thus gives

    log[G(r/2)/G(r/4)]
      <= {log[(1/2+A0r)/(1/4-A0r)]
          /log[(1-A0r)/(1/2+A0r)]}
                                      log[G(r)/G(r/2)]. (R30)

The factor is 1+O(r), bounded above by 1+C r for small r. On r_j=2^(-j)r_0 its products stay bounded, since sum_j r_j is finite. Hence every successive logarithmic ratio of G is bounded. Iteration gives G(r_j)>=c r_j^N0 for some finite N0, and monotonicity of G gives such a bound for all small r. A zero full smooth Taylor jet of v at 0 would instead imply G(r)=O(r^M0) for every M0, a contradiction. The divergence identities hold at regular radii and in integrated form by absolute continuity; all the balls are local, so no global star-shaped domain is assumed.

For a real Helmholtz field u in dimension three, v(z,t)=exp(kt)u(z) is harmonic in one additional variable. Its graph domain is the product of the original smooth graph with the t direction, and its zero trace and smoothness are preserved. A zero full jet of u gives a zero full jet of v. This proves finite boundary order for the actual real phase projections at each original smooth wall point. It does not analytically continue a wall or a material-side solution.

**The entire real filtration, not just the complex first origin.** Let V=span_R{Re U,Im U} on E. Equation (R28) gives dim_R V=2. For every integer r>=0 define V_r to consist of the constant real combinations whose normal Taylor sections of W=h^(1/2)U of degrees <r vanish identically along the ENTIRE curve. These are decreasing real subspaces, V_0=V, and their intersection is zero. Indeed a nonzero member of the intersection has all normal coefficient functions zero; all of their longitudinal derivatives are zero as well. Its full smooth jet at each curve point is then zero, contradicting finite boundary order from its own wall.

Because V is finite-dimensional, V_r is eventually zero. The leading-coefficient map on V_n is linear, has kernel V_(n+1), and for a nonzero graded quotient lands in K_n^sm by (R27) and its inherited leading equation. Nonzero quotients occur only at n in 3N. Therefore

    2=dim_R V=sum_(r>=0)dim_R(V_r/V_(r+1))
                     <=sum_(n in 3N)dim_R K_n^sm
                     =D_lead.                        (R31)

This is the actual original-source consumer of the COMPLETE leading family. It is valid when a phase first appears at a higher n, when its longitudinal amplitude vanishes at some s_j, and when its local resonant exponent exceeds one. Only a constant real combination with ALL lower sections zero uses the homogeneous leading equation. Arbitrary later coefficients of the original field can have nonzero older forcing; (R31) does not replace those forced equations. The two graded dimensions can arise in one degree or in two different degrees, and that is why a same-degree bound of one never suffices by itself.

## 10. Combined candidate statement and exact boundary of the result

For the fixed original coefficient-one scattering problem and the entire exposed curved third-angle entrance of section 8, use the exact coefficients (R27). Conditional on that inherited complete curved necessary equation, equal far fields require (R31). Thus each of the following fully specified scalar conditions excludes equal far fields for that original pair:

1. P has a NONEMPTY zero set, every zero is simple, the signs (R17) hold, and (F,C,H) is not identically zero. The singular classification (R18) gives D_lead<=1.
2. P has a NONEMPTY zero set, every zero is simple, the two bulk signs hold, F is not identically zero, and the exact residual sum in (R19) is <=1. In particular this is a finite complete matrix condition when B_bad is finite and the sum of its nullities is <=1.
3. P is nowhere zero, I!=0, D0>0, and Vstar<30|I|. The balanced bound (R24) with (R22)–(R25) gives D_lead<=1. The previously stated B1 condition Vstar<15|I| is a valid contained sufficient class. The other regular subclasses from R2 continuation02 remain unchanged by identity.

The local simple-zero theorem and the exact global matrix and determinant statements are available without these sign restrictions. They are necessary leading-amplitude descriptions; they are not a realization theorem for a physical field, an all-source positivity result, or a proof that the total dimension is small for arbitrary coefficients. Multiple zeros, flat zeros and zero arcs of P require different local analysis and are not covered by (R2)–(R19).

Within the author's intended singular scope, the reconstruction found no further carrying error in the recurrence, smooth sufficiency, no-flat passage, cyclic gluing, determinant sign, full signed energy, cross-degree classification or two-real-phase filtration. The nonempty-zero condition must be made explicit at the lines identified in REVIEW.md. The derivative induction in B1's flat proof can be expanded as (R8), and its valid regular criterion can be strengthened as (R24)–(R25).

The first unpaid GENERAL implication is still a restriction from the COMPLETE original source on D_lead for the actual arbitrary geometry, especially when positive simple-zero point terms survive or the coefficient signs fail. Native accepted planar scope has not been enlarged by relabelling it; all new curved and simple-zero statements remain candidates until their whole carrying statement and proof pass the actual native gate.

B1's distinct continuation03 owns the full degree-n+6 older forcing. This audit does not derive it, inspect it, or substitute independent homogeneous amplitudes for it. The new simple-zero interfaces that such a future argument would have to respect are the exact local obstruction, the shared high resonant datum on both sides, every regular-interval transfer, and the surviving point terms in (R16). No source sign or all-degree cutoff outside the stated hypotheses has been inferred. General N/X/CB/SC remain OPEN.
