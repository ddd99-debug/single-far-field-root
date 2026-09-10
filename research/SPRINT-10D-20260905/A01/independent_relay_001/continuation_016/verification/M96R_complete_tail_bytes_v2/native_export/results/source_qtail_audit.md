# Independent audit of Propositions 5–6 and METHOD

Run: 20260910T133241Z_e83e41a12cd7. RH_MODE=AUDIT_RH. History visibility: supplied packet and fresh deductions only. Required model pair: gpt-6-astra / ultra; effective backend identity is not independently verified. This note does not modify the author proof or promote any project claim.

The supplied sequential-verification, reference-checking, and report-synthesis skills were read. No external-paper theorem is used in these sections. All reconstructions below use the supplied explicit formulas and elementary calculus. The author proof is assessed in its textual order; repairs given below are verifier reconstructions, not assertions that the author supplied those arguments.

## Proposition 5: commutator

Set a_n=(2n+1)i^n. The exact radial identity is

    u'_n=lambda_n u_n + a_n(j'_n-lambda_n j_n),
    j'_n-lambda_n j_n=-i/(r^2 h_n).

The second equality follows from j_n h'_n-j'_n h_n=i/r^2. Conjugating and using the wall identity conjugate(u)=LX gives

    B=L(lambda X)-conjugate(lambda) LX
      -i(2n+1)(-i)^n/(r^2 conjugate(h_n)).

Expanding L yields exactly (30), including the diagonal radiation term, parity tail, and negative-i incident term. Radial differentiation occurs before restriction. The Wronskian also gives Im(lambda_n)=1/(r^2|h_n|^2)>0. No sign error was found.

Given the asserted real-angle source formula g=2 Im(vu'+uv')/(A rho), substitute v=rho^2 E and u=rho^2 E*. For real t,

    Im(Eu'+E*v')=Im(E*(v'-(u')*)).

Therefore (31) follows. Since A=j1'(r)=cos(r) is nonzero at both roots, the right side is entire. It defines the removable quotient g/rho at both poles and forces g to have a rho factor. Factorial coefficients ensure convergence of all differentiated angular series.

GAP S1 — first unsupported implication in this assigned textual scope: the statement that the asserted g is the source of the original quadratic wall equation is not derived. The supplied M02 text gives the first-order trace equation (T), but neither the second-order Taylor wall equation nor its azimuthal projection appears. Consequently the algebraic identity (31) is verified for the displayed source; the displayed source's identification with the original nonlinear source is a missing step in the submitted proof. This is not a counterexample to the proposed formula.

An explicit repair is available. Write the total field as U0+epsilon W+(epsilon^2/2)V+..., where W=F-U0, and the wall radius as r+epsilon H+(epsilon^2/2)K+..., with H,K real. The quadratic trace equation is

    V+2H W'+H^2 U0''+A q K=0.

At a root, W'=F'-Aq and U0''=-2Aq/r. Divide by q=rho exp(i phi) and take imaginary parts. Since H=-F/(Aq) is real, all terms involving K, -Aq and U0'' disappear, leaving

    Im(V/q)=2 Im(F F'/q^2)/A.

The azimuthal average gives Im(S)=2 Im(uv'+vu')/(A rho), where S is the coefficient of exp(i phi) in V. This is precisely the claimed g, with the literal-second-derivative convention just specified. The submitted proof must state the convention to remove possible factors of two.

## Proposition 5: differentiated radial asymptotics and (32)

Differentiating the finite normalized sum (11) is legitimate. If the coefficient error in (12), with the omitted terms extended by a_(l,s)=0 for s>l, is bounded by 10(1+s)^4/l^2, its differentiated exponential-series error has absolute majorant

    (10/(a l^2)) sum_(s>=0) s(1+s)^4 b^s/s!.

This is finite and independent of r in [a,b] and l. Differentiating the prefactor exp(ir) also preserves an O(l^-2) remainder. Thus the normalized h expression has both a value and derivative remainder O(l^-2), and logarithmic differentiation gives

    lambda_n=-(n+1)/r+r/(2n)+O(n^-2),
    lambda_(n+2)-conjugate(lambda_n)=-2/r+O(n^-2).

The argument does not differentiate a bare big-O symbol. It depends on (12)'s validity, which the root's other audit covers.

Using (15), the l=n+2 tail term in (30) equals

    2(2n+1)(-2/r)(-gamma_r^2/((2n-1)(2n+1)))X_n
    =[2 gamma_r^2/(r n)]X_n[1+O(n^-1)].

Higher parity terms have at least two extra inverse powers of n relative to this term; the all-degree coefficient bounds control the whole sum. The diagonal term has a double-factorial-square small multiplier and is negligible. At a, the incident term has base a<beta and is exponentially smaller. At b, 1/conjugate(h_n(b))=-i b^(n+1)/B_n[1+O(n^-1)], giving the leading term

    -(-i)^n b^(n-1)/(2n-3)!![1+O(n^-1)].

It dominates the parity term by a factor comparable to n. Both formulas (32) and their phases are correct, conditional on the previously audited first-field asymptotics.

## Proposition 6: entire convergence

The factorial X_l bounds and a Legendre derivative estimate imply finite exponential type for E and B. Products and coefficient conjugation preserve finite exponential type. For an antiderivative V of g/rho, Rodrigues' formula gives its ordinary Legendre coefficient

    a_l=(2l+1)/(2^(l+1) l!) integral_(-1)^1 V^(l)(t)(1-t^2)^l dt.

Cauchy's bound on a circle of radius l/sigma, with any sufficiently large fixed sigma bounding the exponential type, gives |a_l|<=C K^l/l! after absorbing polynomial factors. Differentiation yields g/rho=sum a_l P'_l. Entire convergence justifies this operation and the derivative-basis expansion. Multiplication of coefficients by geometrically decaying Q_l preserves a factorial bound. The finite-type assertion for Phi follows. This is a standard elementary compression that can be reconstructed from the proof's stated Rodrigues prescription; no false claim was found.

## Proposition 6: scalar equations and low-degree denominators

GAP S2 — the submitted proof does not identify s_l as the imaginary part of an outgoing complex coefficient, does not state the two original scalar boundary equations, and does not derive their connection to the trace norm in the original QTAIL condition. The real quotient (35) can be analyzed as a definition, but that alone does not prove it is the original selected incoming/imaginary-coefficient quantity. No original quadratic equations appear in the supplied linear M02 dependency.

A concrete repair, consistent with S1, is to write

    S(r,t)=sum sigma_l h_l(r) rho P'_l(t),
    sigma_l=alpha_l+i s_l, with alpha_l,s_l real.

Then Im(S)=g at the two walls is exactly

    y_l(a) alpha_l+j_l(a) s_l=g_(a,l),
    y_l(b) alpha_l+j_l(b) s_l=g_(b,l).

Eliminating alpha_l gives (35) whenever y_l(a) is nonzero. If the full outgoing trace sigma_l h_l(a) is rapid, then |s_l h_l(a)|<=|sigma_l h_l(a)|, hence the required necessary rapid bound follows. Conversely, if needed for defining QTAIL, alpha_l=(g_(a,l)-s_l j_l(a))/y_l(a); high-degree boundedness of h_l(a)/y_l(a), the factorial g coefficients, and |j_l/h_l| small show alpha_l h_l(a) is rapid when s_l h_l(a) is rapid. Finite degrees and the separate resonance have no effect on rapidity. These statements must be tied to the author's exact second-derivative normalization.

GAP S3 — (35) is asserted for every l>=2, but Q_l=y_l(b)/y_l(a) has only been shown defined for l>=128. The following determinant argument proves y_l(a)j_l(b)-y_l(b)j_l(a) nonzero. It does not establish the logically separate prerequisite y_l(a) nonzero. The exact M02 certificate tests h and d divisors, not this y divisor. Thus the submitted proof leaves the finite range 2<=l<128 without the necessary justification. The claim is true; an elementary complete proof follows.

At the first j1 root, sin(a)=a cos(a), cos(a)<0 and 4<a<9/2. Recurrence gives

    y2(a)=-cos(a)(3/a^3+2/a)>0,
    y3(a)=-cos(a)(15/a^4+9/a^2-1)<0.

The latter sign follows since 15/4^4+9/4^2-1<0. Then y4=(7/a)y3-y2<0 and y4/y3>7/a>1. If l>=4 and y_l,y_(l-1)<0 with y_l/y_(l-1)>1, recurrence gives

    y_(l+1)/y_l=(2l+1)/a-1/(y_l/y_(l-1))>9/(9/2)-1=1.

Induction proves y_l(a)<0 for every l>=3, completing all low-degree prerequisites. This proof is a verifier-provided repair and is absent from the submitted text.

The determinant argument itself is correct: with z=r j1(r), the identity for compactly supported f is

    integral (|f'|^2+(2/r^2-1)|f|^2)
      =integral z^2 |(f/z)'|^2 >=0.

Density extends the inequality to H1_0(a,b). Adding [l(l+1)-2]/r^2 makes the form strictly positive for every nonzero f and l>=2. A zero determinant would supply a nonzero radial Dirichlet solution r(C j_l+D y_l), contradicting that positivity. This proves the determinant, and after S3's missing prerequisite it proves the denominator in (35).

## Proposition 6: resonance and rapid bound

The shell-current normalization checks exactly. At a wall, v=conjugate(u), so

    integral_(phi=0)^(2pi) Im(conjugate(F) F') dphi
      =2pi Im(vu'+uv')=pi A rho g.

Also integral_(-1)^1 (1-t^2)P'_l(t)dt=(4/3)delta_(l,1), by integration by parts and Legendre orthogonality. Thus the total angular flux is (4pi/3)A g_1, and zero divergence on the shell gives b^2 A_b g_(b,1)=a^2 A_a g_(a,1). Since at a j1 root r^2 A_r y1(r)=-1, this is precisely the compatibility of the two resonant l=1 scalar equations. It adds no high-degree restriction.

Once the actual s_l/trace identification in S2 is supplied, QTAIL implies for every integer N that |s_l h_l(a)|<=C_N l^-N. For high degrees, (9)–(10) give |j_l(b)-Q_l j_l(a)|<=C b^l/(2l+1)!!, and (6) gives 1/|h_l(a)|<=a^(l+1)/B_l. Their product proves (36), retaining every rapid weight. Summation-based and pointwise definitions of rapidity are equivalent after shifting N by two.

The double-factorial expression equals (ab/4)^l/(l!)^2 times a factor bounded by fixed polynomial powers of l. The Legendre/Cauchy first-derivative bound has base 2R+O(1). Applying sum T^l/(l!)^2<=exp(2sqrt(T)) with T=(ab/4)(2R+O(1)) gives precisely sqrt(2ab), not twice or half that value. Polynomial prefactors contribute only O(log R). The bound holds for finite polynomials and for the zero function (interpreting log 0=-infinity). The proof is one-way and does not imply sufficiency. No error was found in (36)=>(34).

## METHOD

For c>0, T(z)=sum(-icz)^n/(n!)^3 is entire, nonzero, and of exact order 1/3; the positive terms on z=iR and the usual factorial saddle give matching growth. With B=E, conjugate(E(t))B(t)=|E(t)|^2 is real at every real t, regardless of the nonzero correction. Both stated annihilation examples are valid auxiliary counterexamples to the proposed general inference and do not satisfy or purport to satisfy the physical DtN equations.

For 0<d<c, exp(-icz)+exp(idz) has coefficients (-ic)^n/n! times [1+(-d/c)^n], so its leading all-degree coefficient asymptotic agrees with exp(-icz), even to every algebraic relative order. On z=-iR it grows like exp(dR), whereas the first exponential decays. The claimed counterexample to inferring the opposite-direction indicator from leading coefficient asymptotics is correct.

The diagnostic tables and stated residuals are explicitly nonpremises. They cannot prove any infinite-degree lower bound and have not been used as such in this audit. The distinction between the first-field order-1/3 correction and the nonlinear mismatch is maintained. No asserted resolution of QTAIL, QTAIL4 or either original fixed-plane-wave alternative was found.

## Finding summary

No false sign, coefficient, phase, growth constant, or auxiliary counterexample was identified in this assigned scope. Three proof-completeness gaps are present under the required strict audit: S1 original quadratic-source identification, S2 original scalar-coefficient and trace/QTAIL identification, and S3 the low-degree y divisor prerequisite. Their elementary repairs are provided above to distinguish missing evidence from falsity. Root must aggregate these with its separate full-proof, first-field, remainder, and exact-certificate audits.
