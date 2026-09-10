# A forced endpoint amplitude and an exact residual for the complete mismatch

RH_MODE=RETHLAS_ONLY. Single lead, no helper or verifier. Requested configuration gpt-6-astra/ultra; effective backend identity UNVERIFIED. These are new scoped author derivations for the root's independent review. The whole forced mismatch is not proved to have positive type.

The new result is a nonzero endpoint amplitude made from the prescribed actual V,T at both radii, with no head variation. Its explicitly defined exponential model has an essential Borel singularity at b. The complete source is decomposed EXACTLY as that model plus a residual retaining every correction and the whole Q operator. An independent calculation proves that Q minus its leading dilation already has a nonzero logarithmic Borel singularity on a simple exponential input. Thus an attempted lower-type dismissal of the residual fails as a general method. Whether this particular full residual cancels the model remains open.

# Definitions and the complete dependency boundary

Let a<b be the first two positive roots of j_1, alpha=a/b, c=alpha^2, beta=b^2/a, gamma_r=b^2/r, and A_r=j_1'(r), r=a,b. The actual root intervals and tangent branches prove 4<a<9/2, 77/10<b<8, alpha<3/5 and A_a<0<A_b. All these are auxiliary dimensionless radial quantities. The original k,d and coefficient-one forcing are unchanged.

Set B_l=(2l-1)!!, L_l=B_l/l!, S_l(w)=i^(-l)P_l(iw). The radial functions are fixed by

    j_l(r)=r^l sum_(v>=0)(-r^2/2)^v/(v!(2l+2v+1)!!),
    y_0(r)=-cos(r)/r, y_1(r)=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

Write

    q_j=h_j(b)/h_j(a), delta_j=q_j-conj(q_j),
    d_j=conj(q_(j+2))-conj(q_j), kappa_j=j(j-1)/(2(2j+1)),
    p_j=kappa_j delta_j/d_j,
    t_j^op=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    G_j^op=(-i)^j(j_j(b)-conj(q_j)j_j(a))/2,
    f_j=(G_j^op-G_(j+2)^op)/d_j, F_l=f_(l-2)-f_l.

The input x is the unique bounded solution of the UNCHANGED system

    -p_(l-2)x_(l-2)+(1-t_(l-2)^op+p_l)x_l+t_l^op x_(l+2)=F_l,
    l>=2, x_0=x_1=0.                                      (D1)

Existence, uniqueness, factorial decay, and restoration of the coefficient-one plane field follow from the full M02 proof and the freshly executed exact finite inverse, with its infinite tail proof. AUDIT.md reconstructs that chain. The numerical value of a truncated solve is not used to define x.

At each radius set X_l=h_l(r)x_l/h_l(a), i^l X_l=U_l+iV_l. Put sigma_l=1/(r^2|h_l|^2), zeta_l=Re(h_l'/h_l). The actual imaginary commutator is

    T_n=-2n(n-1)sigma_n U_n-(2n+1)j_n sigma_n
      +2(2n+1)sum_(s>=1)(-1)^s
        [(zeta_(n+2s)-zeta_n)V_(n+2s)
                       +(sigma_(n+2s)+sigma_n)U_(n+2s)]. (D2)

Every tail and the plane term in (D2) are retained. To avoid confusion, t_j^op is a recurrence coefficient, whereas t_(r,n) below is a Taylor coefficient of the T function.

For j>=128 define Q_j=y_j(b)/y_j(a),

    G_j^0=(-i)^j(j_j(b)-Q_j j_j(a))/2,
    f_j^0=(G_j^0-G_(j+2)^0)/(Q_(j+2)-Q_j),
    x_l^0=f_(l-2)^0-f_l^0, l>=130,
    U_l^0(r)=i^l y_l(r)x_l^0/y_l(a), l>=130.

Set x_l^0=U_l^0=0 below 130. With lambda_l^0=y_l'/y_l, define for n>=130

    D_n^0=(2n+1)/(r^2 y_n)
       +2(2n+1)sum_(s>=1)(-1)^s
                  (lambda_(n+2s)^0-lambda_n^0)U_(n+2s)^0,

and set D_n^0=0 below 130. These comparison heads are literal definitions. The high shifted denominators and all inner y_l(a), l>=1, are nonzero by the separately checked proofs.

In the rest of this paper write

    U_r(w)=sum_l U_l^0(r)S_l(w), D_r(w)=sum_l D_l^0(r)S_l(w),
    V_r(w)=sum_l V_l(r)S_l(w),   T_r(w)=sum_l T_l(r)S_l(w).

Thus the plain functions U_r,D_r here ALWAYS mean the comparison functions, while V_r,T_r are the ACTUAL forced radiation functions. Put u_(r,n)=[w^n]U_r, d_(r,n)=[w^n]D_r, v_(r,n)=[w^n]V_r, t_(r,n)=[w^n]T_r. The full angular conversion is

    [w^n]sum_l Z_l S_l = L_n sum_(s>=0)(n+1/2)_s Z_(n+2s)/s!. (D3)

It includes all internal shells and all resulting low Taylor coefficients. All series are normally convergent. For clarity, F3 denotes Taylor bounds C K^n/(n!)^3; it is closed under fixed derivatives, finite fixed scalings, sums, products and multiplication by polynomials. V_r,T_r belong to F3. U_r,D_r have type at most gamma_r and the sharper polynomially weighted factorial bounds below.

Let Ev f(w)=f(w)+f(-w). Define the FULL reduced source and operator by

    C_r^0 = Ev[V_r''(-w)D_r(w)-U_r''(w)T_r(-w)]/A_r,
    Q(S_l')=[y_l(b)/y_l(a)]S_l', l>=1,
    Psi0=C_b^0-Q C_a^0.                                  (D4)

This is exactly the source in the task. The original complete mismatch and its complete central function differ from Psi0 by F3 functions; their Borel transforms therefore differ by functions holomorphic off zero. No lower bound follows merely from this equivalence.

All necessary source proofs are supplied in full in COMPLETE_DEPENDENCIES.md, bound to their staged bytes in DEPENDENCY_BINDINGS.json. The precise parts used are: M02_COMPLETE_PROOF Lemmas 1--4 for the m=0 inverse; TAIL_PROOF Lemmas 1--2 and Propositions 3--5 for the actual remainder; ACTUAL_SOURCE_PROOF Lemmas 0,2,3 for exact radiation identities and shifted estimates; SIGNED_TRANSFORM_PROOF Lemmas 1--4 for every angular/radial index; COMPLEX_ORDER_BLUEPRINT Lemmas 4--5 and Theorem 6 for comparison and F3 bridges; both supplied clarification documents for the uniform lambda difference and derivative argument. AUDIT.md separately covers all the new abstract proofs and path/Borel dependencies. Their status labels are not premises.

# lemma forced:coefficient-input

## statement

All estimates here hold for every sufficiently large integer n, with uniform constants depending only on the fixed a,b. The actual Taylor coefficients v_(r,n) are positive, and

    t_(a,n)/((n+2)(n+1)v_(a,n+2)) = 2/(a n)+O(n^-2),     (I1)
    t_(b,n)/((n+2)(n+1)v_(b,n+2))
          =-2(1-c)/(c b)+2/(c b n)+O(n^-2),              (I2)
    v_(b,n+2)/v_(a,n+2)=alpha^(n+3)(1+O(n^-1)).          (I3)

Moreover

    log v_(b,n)=n log(b^3/4)-3 log(n!)+O(log n).          (I4)

With C_r=b a^2/(2r^3(1-c)) and ell_r=2C_r/gamma_r=a^2/(b r^2(1-c)), the comparison functions obey

    n!u_(r,n)=(2C_r/gamma_r^2)n gamma_r^n+O(gamma_r^n),
    n!d_(a,n)=O(beta^n),
    n!d_(b,n)=-(2/b)n b^n+O(b^n).                       (I5)

## proof and dependencies

I record the relevant exact source estimates and their derivation to fix the assumptions of this lemma. They apply to the forced x in (D1), not to arbitrary factorial sequences. The finite-Hankel remainder proves the fixed-radius radial expansions through relative order n^-1 with error O(n^-2), including radial derivatives. Exact quotient algebra gives factorial-square theta_j=j_j(a)/y_j(a)-j_j(b)/y_j(b) and

    p_j=-2i kappa_j theta_j/(1-c)(1+O(j^-2)).

Subtracting the real comparison from (D1) first proves an F3 bound. The leading remainder is p_j x_j^0 in degree j+2: the other forcing difference divided by that term is O(j^-3), and the remaining neighbor terms are still smaller. Since x_j/x_j^0=1 plus a superpolynomially small error, rotation and exact transport yield

    V_(j+2)(r)=(a/r)^2 2kappa_j theta_j U_j(r)/(1-c)
                                                      *(1+O(j^-2)),
    V_(l+2)(r)/V_l(r)=gamma_r^2 b^4/(64l^6)(1+O(l^-1)),
    V_l(b)=Q_l V_l(a)(1+O(l^-7)).                       (I6)

Here U_j(r) in (I6) is the rotated ACTUAL degree sequence from (D2); its sharp leading term is positive and identical to the comparison up to F3. This is the sole exception to the subsequent plain-function notation, explicitly marked. These estimates and their complete proofs are TAIL_PROOF Proposition 4 and ACTUAL_SOURCE_PROOF Lemma 0, both reconstructed in the audit.

For (D2), the first V tail has coefficient 8n/r+O(1) multiplying V_(n+2). The remaining V tail is O(n V_(n+4)). At a the sigma terms are exponentially smaller. At b the diagonal radiation contributes, using sigma_n(b)/theta_n=(2n+1)/b*(1+O(n^-2)), the term -2(1-c)(2n+1)^2/(cb)+O(1). The other sigma tails and plane term give only O(1) in this ratio. Thus, before angular conversion, the complete shifted estimates are

    T_n(a)/V_(n+2)(a)=8n/a+O(1),
    T_n(b)/V_(n+2)(b)
             =-2(1-c)(2n+1)^2/(cb)+8n/b+O(1).            (I7)

The uniform difference bound |zeta_(n+2s)-zeta_n|<=C(s+1) and the full factorial ratios justify all the tail estimates here; these are not single-shell definitions. The full proofs of (I6)--(I7), including the cancellations in sigma_n/theta_n, are the cited ACTUAL_SOURCE_PROOF Lemmas 0 and 3.

By (D3) and the six-power adjacent ratio in (I6), angular tails in V and T change their leading degree term by relative O(n^-5). For T this uses (I7), which gives an eventual nonzero leading coefficient. The absolute series is bounded by sum_(s>=1)(C/n^5)^s/s!, after increasing the constant for fixed weights. Since

    L_n/L_(n+2)=(n+2)(n+1)/((2n+3)(2n+1)),

we obtain

    t_(r,n)/((n+2)(n+1)v_(r,n+2))
       = [T_n(r)/V_(n+2)(r)]/((2n+3)(2n+1))*(1+O(n^-5)).

The factor multiplying O(n^-5) is bounded at b and O(n^-1) at a. Substitution of (I7) proves (I1). At b the two retained terms are

    -2(1-c)/(cb)*(2n+1)/(2n+3)
          +8n/(b(2n+3)(2n+1))+O(n^-2).

Their constant is -2(1-c)/(cb); their n^-1 coefficients add to 2(1-c)/(cb)+2/b=2/(cb). This proves (I2), including the coefficient essential for the next cancellation. The actual transport (I6), its full angular conversion, and Q_l=alpha^(l+1)(1+O(l^-1)) prove (I3).

For (I4), the explicit sharp actual radiation term is

    V_l(b)=alpha^(l+1) H_l(1+O(l^-1)),
    H_l=2kappa_(l-2) C_a beta^(l-4)b^(2l-3)
            /((1-c)(2l-7)!!(2l-5)!!(2l-3)!!),
    C_a=b/(2a(1-c)).

All factors in H_l are positive for large l. The double-factorial identities and log(n!)=n log n-n+O(log n) give

    log V_n(b)=n log(b^3/8)-3log(n!)+O(log n).

Multiplication by L_n, whose logarithm is n log2+O(log n), and the full relative 1+O(n^-5) angular factor give (I4).

Finally U_n^0=C_r gamma_r^(n-2)/(2n-3)!!*(1+O(n^-1)). The all-shell conversion changes it relatively by O(n^-1), giving the first formula in (I5) since B_n/(2n-3)!!=2n-1. In D0 the corrected lambda difference makes the entire commutator tail O(U_n^0/n). At a this and the smaller-base plane term give n!d_(a,n)=O(beta^n). At b the plane coefficient (2n+1)/(b^2 y_n(b)) gives, after angular conversion,

    n!d_(b,n)=-(2n+1)b^(n-1)+O(b^n),

because all its higher shells and the commutator contribute O(b^n). This proves (I5). All finite prescribed heads are retained; they do not affect these large-degree estimates.

## scope and reproducibility

This lemma uses the full forced recurrence through the proved sharp radiation term. It does not assert a Mellin representation of V or T, a contour estimate, or any type lower for Psi0. Its first unsupported extension would be summing these asymptotics as a signed exponential asymptotic without further control. The proof uses exact infinite estimates, not the new finite constant checks.

# theorem forced:nonzero-combined-comparison-amplitude

## statement

Using the ACTUAL complete V_r,T_r, define the fixed entire function

    W(z)=[-2 V_b''(z)-a^2 T_b(z)/(b(1-c))]/A_b
                             +a T_a(alpha z)/((1-c)A_a),        (W1)
    Lambda=2[b/A_b-b^4/(a^3 A_a)]>0.

For every sufficiently large integer n,

    [z^n]W / ((n+2)(n+1)v_(b,n+2))
                 =-Lambda/(b(1-c)n)+O(n^-2).                    (W2)

Consequently every sufficiently high Taylor coefficient of W is strictly negative. W is nonpolynomial, belongs to F3, and has exact order 1/3. More precisely its order-1/3 type is 3(b^3/4)^(1/3). No free coordinate of x has been introduced or varied.

## proof

Put c_B=a^2/(b(1-c))=cb/(1-c), c_A=a/(1-c) and A_n=(n+2)(n+1)v_(b,n+2)>0. By (I2), the two outer terms divided by A_n have expansion

    -2-c_B[-2(1-c)/(cb)+2/(cb n)+O(n^-2)]
                          =-2/((1-c)n)+O(n^-2).                (W3)

This is a cancellation in the combined actual amplitude: the constant vanishes, but the next coefficient does not. For an exact check of the rational part, with z=1/n before the O(z^2) error is included,

    -2-c_B[-2(1-c)/(cb)*(2+z)/(2+3z)
                            +8z/(b(2+3z)(2+z))]
       =-4z[2+(1-c)z]/[(1-c)(2+3z)(2+z)].

At the inner radius (I1)--(I3) give

    alpha^n t_(a,n)/A_n
               =alpha^-3[2/(a n)+O(n^-2)].                     (W4)

The O(n^-1) transport correction multiplies an O(n^-1) term and thus cannot change this leading coefficient. Combining (W3)/A_b and c_A(W4)/A_a gives

    2/((1-c)n)[-1/A_b+alpha^-3/A_a]+O(n^-2),

which is (W2). Because A_a<0<A_b, Lambda>0. This proves the eventual strict sign without a numerical threshold or finite-mode assertion.

Closure of F3 under fixed derivatives and scaling proves W is in F3. Equation (I4), the two-degree shift and polynomial factors in (W2) give

    log |[z^n]W|=n log(b^3/4)-3log(n!)+O(log n).                 (W5)

For completeness, this implies the claimed order and type directly. Put A=b^3/4. An absolute upper majorant is a polynomially weighted sum of (A R)^n/(n!)^3. With t=(AR)^(1/3), the unweighted sum is bounded by (sum t^n/n!)^3=e^(3t); fixed polynomial weights cost only a polynomial in t by differentiation of this majorant or its three-index expansion. Hence log M_W(R)<=3t+O(log R). At positive real R, the eventual coefficients have one negative sign. The finitely many earlier terms form a fixed polynomial. Take n=floor(t) in the negative tail; (W5) and the factorial estimate give a term of logarithm 3t+O(log R), larger than that polynomial. Thus log M_W(R)>=3t-O(log R). This proves exact order 1/3 and the type stated.

## scope and first unsupported extension

W is the amplitude obtained by combining the leading comparison expressions in (W1), using the actual forced data at both radii. It is not a computed total effective analytic germ for the full Psi0. The residual below can contribute at exponential type b; the coefficient bounds alone do not identify its local Borel behavior, even after the constant cancellation in (W3). The theorem proves no full endpoint representation or noncancellation statement. No source or verifier status, and no generic head response, is used.

# lemma endpoint:isolated-singularity-of-the-actual-data-model

## statement

Define

    H(w)=w exp(bw) W(-w),
    M(w)=H(w)+H(-w)=w exp(bw)W(-w)-w exp(-bw)W(w).               (M1)

M is even and has exponential type exactly b. Its Borel transform, with Bf(zeta)=sum n![w^n]f/zeta^(n+1), has isolated essential singularities at b and -b. In particular the model has an actual unbounded even-index coefficient subsequence with limsup |n![w^n]M|^(1/n)=b.

## proof

Write W(z)=sum w_m z^m. The exterior product identity and absolute convergence give

    BH(zeta)=sum_(m>=0) (-1)^m(m+1)! w_m/(zeta-b)^(m+2).        (M2)

One can also prove (M2) by expanding w^(m+1)e^(bw) first: its Borel transform is (m+1)!/(zeta-b)^(m+2). The subsequent series is normally convergent whenever zeta!=b because |w_m|<=C K^m/(m!)^3. Thus this is a single-valued holomorphic continuation on C minus {b}. Since infinitely many w_m are nonzero, its Laurent series at b has infinitely many nonzero negative coefficients. Laurent uniqueness makes b an essential singularity, rather than a pole or removable point.

Reflection gives B(H(-w))(zeta)=-BH(-zeta), holomorphic near b because b>0. Hence BM=BH(zeta)-BH(-zeta) retains the essential singularity at b, and by reflection also at -b. Every series here is for the complete W, including its forced finite head.

The elementary upper bound for M is exp(b|w|+O(|w|^(1/3))). If its type were smaller than b, the exterior Borel series would converge and be holomorphic on a disk neighborhood of b, contradicting the just-proved singularity. To justify this implication without Pólya, Cauchy on radius n/T and log(n!)=n log n-n+O(log n) give limsup |n!f_n|^(1/n)<=T for every T greater than the type; the converse follows from exponential Taylor majorants. Thus type(M)=b. Its odd coefficients vanish exactly, which proves the even-index statement.

## scope

This is an essential singularity of a specified component/model formed from actual data, not of the complete source. It is not a change of the physical problem. The following exact residual identity is part of the result, so M is not substituted for Psi0.

# proposition endpoint:complete-exact-residual

## statement

Set ell_r=a^2/(b r^2(1-c)),

    P_r(w)=ell_r gamma_r^2 w exp(gamma_r w),
    Dhat_a(w)=0, Dhat_b(w)=-2w exp(bw),
    L_r(w)=Ev[V_r''(-w)Dhat_r(w)-P_r(w)T_r(-w)]/A_r,
    E_r(w)=Ev[V_r''(-w)(D_r-Dhat_r)(w)
                          -(U_r''-P_r)(w)T_r(-w)]/A_r.

The hats denote explicitly chosen comparison expressions; neither actual D_a nor U_r'' is equated to them. Let D_alpha f(w)=alpha^2 f(alpha w), introduced solely to specify an exact difference operator. Then

    C_r^0=L_r+E_r,
    L_b-D_alpha L_a=M,
    Psi0=M+R,
    R=E_b-Q E_a-(Q-D_alpha)L_a.                                (R1)

Every function in (R1) is entire and every Q action is the original complete derivative-Legendre spectral operator. All finite heads, original plane terms, unbounded radiation/angular tails, both reflected terms and all radial indices occur in (R1). In particular there is no equality Q=D_alpha.

The large-factor remainders have the useful quantitative bounds

    n!|[w^n](U_r''-P_r)|<=C gamma_r^n,
    n!|[w^n]D_a|<=C beta^n,
    n!|[w^n](D_b-Dhat_b)|<=C b^n.                               (R2)

The residual R has exponential type at most b. No smaller type or noncancellation claim is made.

## proof

The first equality is exact algebra in (D4). Since ell_b b^2=a^2/(b(1-c)) and alpha^3 ell_a beta^2=a/(1-c), direct substitution into L_b-D_alpha L_a gives (M1) with the precise W in (W1). The map D_alpha commutes with reflection; this checks both terms, including their signs. Inserting C_a^0=L_a+E_a and C_b^0=L_b+E_b into (D4) proves the last two equalities of (R1).

Equation (I5) implies

    n![w^n]U_r''=(n+2)!u_(r,n+2)
               =2C_r(n+2)gamma_r^n+O(gamma_r^n),
    n![w^n]P_r=ell_r gamma_r n gamma_r^n
               =2C_r n gamma_r^n.

Their difference proves the first bound in (R2). The others are exactly (I5). Increasing C covers every finite n. These are genuine full coefficient bounds; no finite coefficients are declared zero. Multiplication by the complete F3 functions keeps E_r at type <=gamma_r. L_r has that same upper type. The proved complete divided-difference bound contracts type by alpha, giving type(R)<=b since alpha beta=b.

## direct attempt beyond the identity

The loss of a factor n in (R2), compared with the leading comparison, suggested trying to prove R smaller than M near its Borel singularity. On the ordinary entire-function scale this does not give a smaller exponential type: n^A gamma^n/n! and n^(A-1)gamma^n/n! have the same type. On a local Borel scale one would need a continuation of the actual remainder factors and a relative bound against the essential singularity (M2), after the complete Q action. Neither the abstract common-F endpoint theorem nor the finite rational-symbol Mellin closure provides this angular/radial/full-source representation automatically. The next proposition supplies an exact adverse test of the proposed simpler type argument.

# proposition radial:the-exact-correction-already-has-type-b

## statement

For the ACTUAL radial operator Q at the designated a,b, define

    Z(w)=(Q-D_alpha)exp(beta w).

Then, as n tends through all positive integers,

    n![w^n]Z=alpha^2 b^n[d/n+O(n^-2)],
    d=-(b^2-a^2)^2/(4a^2)<0.                                  (Q1)

Thus Z has exact exponential type b. Its exterior Borel germ is unbounded at the actual point b; more precisely, as real zeta decreases to b from above,

    BZ(zeta)=(b^2-a^2)^2/(4b^3)*log(1-b/zeta)+O(1).             (Q2)

This is an exact result on Q and a specified exponential test input. The test input is not the forced source and (Q2) is not a verdict about Psi0.

## proof

The full radial Taylor formula is

    n![w^n]Q exp(beta w)=sum_(j>=0)beta^(n+2j) Delta_(n,j),
    Delta_(n,j)=Q[lambda_(n+1),lambda_(n+3),...,lambda_(n+2j+1)],
    lambda_l=l(l+1).

Its exact denominators and every term are justified by the already proved divided-difference bound. From the complete radial asymptotic,

    Q_l=alpha^(l+1)(1+s/l+O(l^-2)), s=(b^2-a^2)/4.

The j=0 term is alpha^(n+2)beta^n(1+s/n+O(n^-2)). The next divided difference is exactly

    Delta_(n,1)=(Q_(n+3)-Q_(n+1))/(4n+10)
               =alpha^(n+2)[(c-1)/(4n)+O(n^-2)].

For the ENTIRE remaining sum, divide by alpha^(n+2)beta^n and bound it by

    M sum_(j>=2)[beta^2(1+alpha^2)/(4n+10)]^j/j!=O(n^-2).

Thus no fixed radial truncation is a premise. Subtracting the exact dilation coefficient alpha^2 b^n gives (Q1), since

    s+beta^2(c-1)/4
       =(b^2-a^2)/4+(b^4/a^2)(a^2/b^2-1)/4
       =-(b^2-a^2)^2/(4a^2).

The coefficient/type equality proves the exact type. For (Q2), put t=b/zeta in the exterior convergent series. Its O(n^-2) remainder is bounded as t increases to one, since sum n^-2 is finite; the finite head is also bounded near b. The leading series is

    alpha^2 d/zeta * sum_(n>=1)t^n/n
                   =-alpha^2 d/zeta * log(1-t).

Replacing 1/zeta by 1/b changes this by a bounded quantity tending to zero. Since -alpha^2 d/b=(b^2-a^2)^2/(4b^3), (Q2) follows. A holomorphic extension through b would be bounded in a neighborhood of b, impossible by this logarithmic divergence.

## adverse test and its precise impact

This preserves the exact Q, both radii, its low coefficients and every radial index, and refutes the assertion that its O(1/n) correction to dilation must be of smaller exponential type. It does not refute noncancellation of (R1). In particular (Q2) is not being used to assert that the specific residual R has a logarithmic rather than an essential singularity: multiplying by a nonpolynomial F3 factor may change the local singularity, and the actual complete R has additional terms.

# Attempt outcome and one first open arrow

Three mechanisms were screened without delegation: a full local endpoint decomposition (worked above), the exact Borel radial PDE with both Cauchy data, and a fixed-delta local-path signed contour. The endpoint mechanism now has a forced, nonzero combined amplitude W, its explicit essential Borel model M, and the exact residual R. The PDE identities retain the characteristic families r*zeta=constant and zeta/r=constant and the forcing zeta H(r,0)+H_w(r,0); no singularity propagation theorem was obtained. The path method retains its valid kappa<delta^2/8 error but still requires a signed lower and admissible contour. No generic head perturbation was used to replace the actual value.

The immediate counterattack to the new critical implication used the exact Q correction above. A second, purely abstract test is that a residual with only the established mixed growth bounds can equal -M: for instance e(w)=-wW(-w) is F3, so exp(bw)e(w) and its reflection have exactly those coarse bounds and cancel M. This does not satisfy the particular formula for R; it proves only that the present norm classes cannot decide the question. The actual H=>C test is therefore inconclusive, rather than a counterexample to the forced source.

One first unresolved implication remains:

> For the unique forced x in (D1), the COMPLETE residual R in (R1) does not cancel all nonzero Borel singularities of M; equivalently, BM+BR does not extend single-valuedly and holomorphically throughout zeta!=0.

A stronger local sufficient step is to construct BR on a punctured neighborhood of b and show it cannot cancel the infinite principal part (M2). That is a suggested next proof obligation, not a new assumption. The local Mellin closure is not yet established for the required full angular product and radial action. Any proof that discards flat radiation must also bound that exact discarded contribution after these operations. No such deletion has been made here.

The new W theorem and radial-defect theorem are exact scoped results. The model theorem is deliberately labeled and accompanied by the full residual; it is not a solution to the forced positive-type question. Positive type of Psi0, actual QTAIL/QTAIL4, and both original obstacle alternatives remain undecided.

## Reproducibility and external source scope

Fresh permitted-interpreter runs are bound in logs/relay001/continuation_016_mellin_borel/execution.json and endpoint_execution.json. They retain stdout/stderr and source hashes. The full M02 interval report, all local Mellin finite checks and new rational/actual-radius constant checks are preserved. They do not compute a signed-growth certificate. Every historical failed source/report remains unchanged; no failed verifier run exists because no verifier was called.

The native theorem search was called after complete matching reads; all five results were off-target for this singularity/endpoint question. Their hypotheses concern half-plane factorization, phase retrieval or specified Cauchy measures, not the forced source, so no paper theorem was imported. Raw search output is saved. Primary DLMF definitions were downloaded inside matching refs/retrieval, extracted, and read. The only source identities used in the complex-order dependency are the following complete statements, all at positive real argument so the principal powers use the real logarithm:

- paper_id=NIST-DLMF-Ch10, theorem_id=10.2.2: J_nu(r)=(r/2)^nu sum_(k>=0)(-r^2/4)^k/(k!Gamma(nu+k+1)); fixed r>0, complex nu. The normally convergent series defines the function and can be checked against the Bessel ODE termwise. [Source](https://dlmf.nist.gov/10.2#E2).
- paper_id=NIST-DLMF-Ch10, theorem_id=10.2.3: Y_nu(r)=(cos(pi nu)J_nu(r)-J_(-nu)(r))/sin(pi nu), for noninteger nu, with the removable limit at integer nu. The identity J_(-N)=(-1)^N J_N follows by shifting the same series and proves removability. [Source](https://dlmf.nist.gov/10.2#E3).
- paper_id=NIST-DLMF-Ch10, theorem_id=10.4.3: H1_nu=J_nu+iY_nu and H2_nu=J_nu-iY_nu, with the same branches. [Source](https://dlmf.nist.gov/10.4#E3).
- paper_id=NIST-DLMF-Ch10, theorem_id=10.47.3--6: j_n=sqrt(pi/(2r))J_(n+1/2), y_n=sqrt(pi/(2r))Y_(n+1/2), h_n^plus/minus=sqrt(pi/(2r))H1/2_(n+1/2), for nonnegative integer n and r>0. Their complex-degree extension is explicitly defined in the complete dependency and checked at integer degree; no DLMF complex-degree theorem is silently inferred. [Source](https://dlmf.nist.gov/10.47).
- paper_id=NIST-DLMF-Ch5, theorem_id=5.5.3: Gamma(nu)Gamma(1-nu)=pi/sin(pi nu), nu not an integer. The complete dependency derives it from the beta integral and a keyhole contour in 0<Re nu<1, followed by meromorphic continuation. [Source](https://dlmf.nist.gov/5.5#E3).
- paper_id=NIST-DLMF-Ch5, theorem_id=5.9.1 with mu=1 and its coefficient z=1: Gamma(nu)=integral_0^infinity t^(nu-1)e^-t dt for Re nu>0. This Euler integral is used to derive the explicit Gamma bound; no complex Stirling theorem is imported. [Source](https://dlmf.nist.gov/5.9#E1).

arXiv id is not applicable for each DLMF entry. The new W, residual and Q-defect proofs require no external theorem beyond the explicitly reconstructed source estimates and elementary entire/Laurent series analysis. The general Pólya theorem and any source acceptance are not dependencies.


# theorem original:fixed-incidence-obstacle-alternatives

## statement
# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.


## proof

The statement immediately above is the complete unchanged original problem
and independent protocol from the authoritative input, byte for byte up to
the new matching-task delimiter. Its general verifier clause is preserved
as source text; the subsequent task-specific instruction and current user
instruction prohibit a verifier in this run and expressly permit this
substantive checkpoint for the root's independent verification.

No proof of alternative A and no construction satisfying alternative B has
been obtained. The preceding scoped results concern the designated forced
auxiliary radial source. They neither change the prescribed k,d or incident
amplitude nor establish an admissible physical obstacle pair. The one first
open arrow for this lane is the complete residual noncancellation stated
above: B(Psi0)=BM+BR must be shown not to extend single-valuedly and
holomorphically throughout zeta!=0. All terms of the source-defined R are
retained. No unproved application is made a hypothesis of the original target.

Terminal verdict: CHECKPOINT.
