# Independent nonlinear-source audit

Run: `20260910T130925Z_e83e41a12cd7`.
RH_MODE: `AUDIT_RH`. History: supplied current packet and fresh calculations only.
Requested role: gpt-6-astra / ultra; effective backend identity UNVERIFIED.
This is a bounded reviewer contribution, not the root terminal verdict.

## Scope and dependency boundary

Checked current PROOF Propositions 5 and 6 and the mathematical claims and auxiliary inference counterexamples in METHOD. Earlier construction and asymptotics of x and X are conditional dependencies to be audited by the root. No M13, M24, M35, M95, higher jet result, private history, prior verdict, or finite diagnostic is used.

## Proposition 5: sequential checks

1. Let U_n be the ordinary Legendre coefficient of u. At a wall, conjugate(U_n)=(LX)_n. Differentiation before restriction gives

   `u'_n=lambda_n U_n-i(2n+1)i^n/(r^2 h_n)`.

   This follows from `j'_n h_n-h'_n j_n=-i/r^2`. Conjugating and subtracting from `L(lambda X)` gives (30), including its negative incident term. The diagonal coefficient is `-n(n-1)(lambda_n-conjugate(lambda_n))X_n`; the parity tail has `lambda_l-conjugate(lambda_n)`. Both phases match the printed formula.

2. `Im(lambda_n)=1/(r^2 |h_n|^2)>0`, so the radiation sign check is valid.

3. The factorization `v=rho^2 E`, `u=rho^2 E*` on the wall gives

   `Im(E u'+E* v')=Im(E*(v'-(u')*))`.

   Thus the given real source `g=2 Im(vu'+uv')/(A rho)` has exactly the entire normalized extension (31). This is a removable polar division, not an assertion that rho itself is entire. At either pole the original source extends with factor rho.

4. The differentiated remainder needed for lambda is controlled: differentiating the finite reversed-Hankel sum multiplies the absolute coefficient majorant by at most s/a. The exponential moment of this additional polynomial factor is finite uniformly for r in [a,b]. The error and its first radial derivative are consequently O(n^-2). Dividing the normalized sum, which is 1+r^2/(4n)+O(n^-2), gives

   `lambda_n=-(n+1)/r+r/(2n)+O(n^-2)`

   and `lambda_(n+2)-conjugate(lambda_n)=-2/r+O(n^-2)`. This step does not differentiate an unsupported bare O-term.

5. From the conditional sharp X asymptotic,

   `X_(n+2)/X_n=-gamma_r^2/((2n-1)(2n+1)) [1+O(n^-1)]`.

   The first parity term in (30) is therefore `2 gamma_r^2 X_n/(rn)[1+O(n^-1)]`; later terms and diagonal radiation are smaller. At a, the incident contribution has base a<beta and is exponentially smaller. At b,

   `-i(2n+1)(-i)^n/(b^2 conjugate(h_n(b)))`
   `=-(-i)^n (2n+1)b^(n-1)/(2n-1)!! [1+O(n^-1)]`,

   which equals the second formula of (32). It dominates the parity tail by a factor comparable to n. No error in (30), (31), or (32) was found.

## Proposition 6: sequential checks

1. Finite exponential type and associated-Legendre coefficients reconstruct rigorously. If H is an entire antiderivative of g/rho with `|H(z)|<=C exp(tau |z|)`, Cauchy's estimate on radius l/tau gives

   `sup_[-1,1]|H^(l)|<=C exp(tau) l! (e tau/l)^l`.

   Rodrigues and l integrations by parts yield

   `H_l=(2l+1)/(2^(l+1) l!) integral_-1^1 H^(l)(t)(1-t^2)^l dt`.

   Hence `|H_l|<=C K^l/l!` after absorbing polynomial factors in K. Differentiating the uniformly convergent Legendre series gives g/rho=sum H_l P'_l. Multiplication by Q_l preserves a factorial bound. Thus Phi is entire of finite exponential type.

2. The ground-state argument does prove determinant nonvanishing for all l>=2. For z=r j1(r), the endpoints are its consecutive zeros and z has no interior zero. For compactly supported smooth f the exact identity is

   `integral (|f'|^2+(2/r^2-1)|f|^2)=integral z^2 |(f/z)'|^2>=0`.

   Density extends nonnegativity to H1_0; a one-dimensional Hardy estimate also gives the stated full identity there. Adding `(l(l+1)-2)/r^2` makes the form strictly positive on nonzero f. A vanishing radial determinant would give a nonzero Dirichlet solution contradicting this.

3. Determinant nonvanishing alone does not license division by y_l(a), but its missing low-degree check is elementary and fully reconstructible from the supplied recurrence. At a root, sin(a)=a cos(a), cos(a)<0, and

   `y2(a)=-cos(a)(3+2a^2)/a^3>0`,
   `y3(a)=-cos(a)(15+9a^2-a^4)/a^4<0`.

   The latter polynomial is negative for a>4. Then y4=(7/a)y3-y2<0 and |y4|>|y3|. For l>=4, `(2l+1)/a>2`, so negative y_l with increasing absolute values propagate to every later degree. Thus y_l(a) is nonzero for every l>=2. This is recoverable omitted algebra, not a counterexample to the claim.

4. The degree-one flux factor is exactly correct. Azimuthal integration removes cross terms and, since v=conjugate(u),

   `integral_0^(2pi) Im(conjugate(F) F') dphi=pi A_r rho g_r`.

   Also `integral_-1^1 (1-t^2)P'_l(t)dt=(4/3)delta_(l,1)`. The full radial flux is `(4pi/3)r^2 A_r g_(r,1)`. Conservation gives precisely the printed relation. At a root the Wronskian gives `y1(r)=-1/(r^2 A_r)`, so this is exactly the l=1 scalar compatibility.

5. There is a notation/definition boundary at (35). The packet does not display the scalar wall equations or explicitly state whether s_l denotes the complete outgoing coefficient or the real component selected by elimination. For the source convention in (31), the natural condition is

   `Im(C_l h_l(a))=g_(a,l)`, `Im(C_l h_l(b))=g_(b,l)`.

   Write C_l=A_l+i B_l with real A_l,B_l. Then

   `g_(r,l)=A_l y_l(r)+B_l j_l(r)`

   and the quotient in (35) equals B_l=Im(C_l), not C_l. Formula (35) is correct if s_l is explicitly B_l. One can also read (35) as defining a new real sequence, but then its identification with the named original actual QTAIL remains unstated in the supplied packet. This is a missing definition/derivation, not a demonstrated false quotient assertion.

   The repair is straightforward and preserves the necessary theorem: state s_l=B_l and the two scalar equations. Since

   `A_l h_l(a)=g_(a,l) h_l(a)/y_l(a)-(s_l h_l(a)) j_l(a)/y_l(a)`,

   the factorial source and bounded h_l(a)/y_l(a), j_l(a)/y_l(a) show that rapidity of s_l h_l(a) is equivalent to rapidity of the full C_l h_l(a). The precise projection inequality is

   `|s_l h_l(a)|=|Im C_l| |h_l(a)|<=|C_l| |h_l(a)|=|C_l h_l(a)|`.

   It already suffices for the necessary bound. With a real-part boundary convention, `Re(C_l h_l)=g_l`, the eliminated quotient instead equals Re(C_l), and the identical projection inequality applies. The required repair is to specify the actual convention, define s_l as that scalar component, display both wall equations, and establish the identification with the named original QTAIL. Under the rapidity sentence as stated, the implication (35) to (36) to (34) is valid. This observation does not disprove the necessary estimate.

6. Conditional on this scalar interpretation, (36) is correct for every N. The denominator is bounded in modulus by C b^l/(2l+1)!! and 1/|h_l(a)|<=a^(l+1)/(2l-1)!!. The double-factorial product is bounded above and below by fixed constants times `4^l (l!)^2`. Cauchy's bound for P'_l uses base `R+1+sqrt(1+(R+1)^2)=2R+O(1)`. The bound `sum T^l/(l!)^2<=exp(2sqrt(T))` therefore yields exactly sqrt(2ab) in (34). Finite polynomials contribute only O(log R), and zero satisfies the displayed inequality with log(0)=-infinity. No sufficiency or nonlinear lower bound follows.

## METHOD checks

1. The order/type constants quoted numerically agree with (23): a direct installed-interpreter arithmetic check gives 17.49011992037621 and 14.599811107645278. This arithmetic is diagnostic, not interval evidence.
2. T(z)=sum(-ic z)^n/(n!)^3 has order 1/3 by its Taylor coefficients. For E=exp(-ic z)+iT and B=E, `Im(conjugate(E(t))B(t))=0` for every real t. Thus the advertised inference counterexample is valid. The simpler E=B exponential example is also valid.
3. Adding exp(+id z), 0<d<c, changes the normalized Taylor coefficients of exp(-ic z) by `(-d/c)^n`, smaller than every inverse power, while on z=-iR it yields growth exp(dR). Therefore all-degree leading coefficient asymptotics alone do not determine the opposite directional indicator. This auxiliary counterexample is valid.
4. The text correctly distinguishes the first-field correction, nonlinear convolution, and actual two-radius mismatch; order 1/3 alone cannot violate the order-at-most-1/2 necessary class. The proposed Borel/directional route explicitly leaves its first substep unresolved and makes no theorem assertion about its success.
5. The N100/N160, N240, and commutator numerical summaries were not independently reproduced because their raw programs/reports are expressly deferred to another native export. They are nonpremises and cannot establish an all-degree conclusion. Their claimed observed values are unverified observations in this audit, not accepted exact evidence and not evidence that a theorem is false.

## Scope and reproducibility

No P5 identity, asymptotic factor, flux constant, METHOD inference counterexample, or P6 growth constant was refuted. The explicit identification of s_l and original actual QTAIL is the first unresolved dependency in this bounded review; the root decides whether the supplied sentence defining QTAIL suffices as a local definition or requires a recorded gap concerning its claimed original meaning. This does not resolve actual QTAIL, QTAIL4, or either original inverse-obstacle alternative.

The exact source/certificate execution and comparison are outside this review and must remain a separate root dependency. No external theorem is used here. One installed-interpreter command evaluated the two numerical type expressions; no environment was installed or changed. Relevant detailed findings were appended to the run's statement_checks memory channel.
