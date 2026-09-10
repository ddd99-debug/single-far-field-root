# Independent radial dependency review for M101

RH_MODE=AUDIT_RH. Allowed visibility: the current restored task packet and its complete supplied source proofs only. Required model configuration: inherited gpt-6-astra / ultra; no alternate model or helper was called. No historical verifier verdict, source acceptance label, or author `SOURCE_AUDIT.md` was used as a premise. The root reviews the finite certificate/code and the new N1–N22 proof separately.

The bounded result is: **no critical error or gap was found in the imported analytic M02, source-normalization, real-degree radial-derivative, full-commutator, and actual-W subchain specified below.** The M02 finite numerical premises are explicitly reserved to the root's independent integer-arithmetic check; this report reconstructs how those premises connect to the infinite result. It does not accept the unrelated M13/M24/M35 or higher nonlinear wall claims.

## Read scope and order

I read `AGENTS.md` and the sequential-verification skill before checking sources, and subsequently read the reference-checking and report-synthesis skills. The mathematical source reads, each in full and in its textual order, were:

1. `amplitude/STATEMENT.md`;
2. `M02_COMPLETE_PROOF.md`;
3. `TAIL_PROOF.md`;
4. `ACTUAL_SOURCE_PROOF.md`;
5. `NEW_AUTHOR_CLARIFICATIONS.md`;
6. `NEW_AUTHOR_BRIDGE_REPAIR.md`;
7. `AUTHOR_NATIVE_BRIDGE_CLARIFICATIONS.md`;
8. `native/PROOF_NEW.md`;
9. `amplitude/PROOF.md`;
10. the supplied original task and current `generation/results/relay001/continuation_016_endpoint_residual/PROOF_NEW.md`.

Relative source names in items 1–9 are under the restored `generation/data/relay001/continuation_016_endpoint_residual.refs/` directory. Content outside the import boundary was read for context but is not accepted through this bounded review. In particular, the optional complex-order continuation, its Bessel/Gamma references, nonlinear higher jets, full signed-source lower bound, and physical obstacle alternatives are not premises of the present real-degree checks.

## 1. M02_COMPLETE_PROOF: definitions and Lemma 1

The exact field normalization is preserved: `r=k|x|`, `t=x dot d/|x|`, and `p=exp(irt)` equal the specified coefficient-one plane wave. The seed `U0=j1(r)rho exp(i phi)` is a different, explicitly auxiliary field. The associated functions are `rho^m P_l^(m)` without a Condon sign. These conventions agree with the later source formulas.

The stated spherical `j`, `y`, and outgoing `h=j+i y` normalizations agree in degrees zero and one. Their Wronskian is `j y' - j' y=1/r^2`. Consequently `h` never vanishes at positive real radius. At a root of `j1`, direct substitution gives `A_r=j0(r)=cos r`, `y1(r)=-1/(r^2 A_r)`, and `j1''(r)=-2A_r/r`. These signs matter later and are consistent.

For `z=rh_l`, the equation for `K=|z|^2` is `K'''+4(1-l(l+1)/r^2)K'+4l(l+1)K/r^3=0`. Its coefficient recurrence gives the positive Hankel modulus polynomial with top coefficient `((2l-1)!!)^2`. The descending-term majorant gives the claimed Hankel upper bound, and the absolute `j` series gives its claimed bound. These estimates hold on an unsampled infinite tail.

Using the isolated-root bounds `4<a<9/2`, `77/10<b<8`, and `alpha<3/5`, the high-degree quotient bound is at most `alpha^2 exp(b^2/(j+3)+a^2/(j+1)) < (9/25)exp(2/3)<18/25<3/4`. Reverse triangle then gives `|d_j|>|q_j|/4`. The quotient-conjugation estimate and explicit double factorials give the stated small `delta_j`, `p_j`, `t_j`, and exact epsilon ratio. The reciprocal `q_j` bound only incurs a fixed geometric factor and preserves factorial forcing.

Finding: checked; critical errors `[]`; gaps `[]`.

## 2. M02_COMPLETE_PROOF: Lemma 2, restricted to m=0

The angular identity is derived from the Legendre equation and differentiated recurrence. Its `m=0` specialization is

`rho^2 P_l''=-l(l-1)P_l+2 sum_(j<=l-2, parity)(2j+1)P_j`.

Projecting both wall equations and eliminating the zero-sector outgoing coefficient therefore gives the displayed `Bm`. The two same-parity differences give `Sm` and the tridiagonal system `Am`; the shift signs match the later unchanged recurrence N4.

The norm is the supremum of the complex coefficient norm `|Re|+|Im|`. On `A0=(principal block 2..129) direct-sum I`, the finite premise is a certified inverse norm below 13, weakened to `10^6` for the analytic comparison. The join is included: the omitted head-to-tail entries are `t128,t129`; the first tail-to-head entries include `-p128,-p129`. A tail row with n>=130 is bounded by `64(n+6)E_(n-2)` in the coefficient norm. At n=130 this is `8704 E128`, and subsequent rows decrease rapidly; the join terms are smaller than the common `10^5 E128` bound. Thus there is no missing coupling at the finite/infinite split.

Under the finite premise, `||A0^-1(A-A0)||<10^-94` makes the Neumann inverse valid on the full bounded-sequence space. The actual forcing is factorial: its only divisions have finite nonzero head denominators and geometric high-degree reciprocal bounds. Rearranging the unchanged recurrence bounds `x_n` by this factorial forcing plus the bounded solution norm times a polynomially weighted epsilon tail. This proves factorial decay of the actual infinite solution without estimating that solution by a finite truncation.

The proof checks the constants of summation: `Y_j=p_j x_j+t_j x_(j+2)+f_j` tends to zero, and `Y_j-Y_(j+2)=x_(j+2)`. Summing to infinity restores the genuine parity tail for j=0,1 as well. The eliminated wall residual is constant on each parity and tends to zero. Formula `Rc` consequently restores both walls, including the lowest modes. Factorial parity tails are factorial, so both trace sequences have the required regularity. A rapid competing solution gives a bounded solution of the same invertible system, which proves the relevant uniqueness.

Finding: analytic implication checked, with the finite integer-arithmetic premise reserved to root; critical errors `[]`; gaps `[]`.

## 3. M02_COMPLETE_PROOF: Lemmas 3–4 and actual forcing

The exact interval premise and its LU reconstruction are visibly stated as computational evidence, not inferred from a rounded residual. I did not substitute the reported decimal inverse values for the root's independent code/certificate audit.

Rodrigues integration gives plane coefficients `(2l+1)i^l j_l(r)`. Hence the selected paired source is `(2l+1)(-i)^l j_l(r)`, and `v-conj(u-p)=conj(p)` is exactly `v=conj(u)`. An additional useful algebra check is

`j_j(b)-conj(q_j)j_j(a)=(q_j-conj(q_j))h_j(a)/2`.

It follows by writing `2j=h+conj(h)`, and confirms that the forcing has neither a lost factor two nor a changed phase.

The reconstructed `v=rho^2 E` forces `u=rho^2 E*` on each wall. The displayed real height is smooth through the poles because it uses the Cartesian harmonics `rho exp(+-i phi)`, and it gives `F=-A_r rho exp(i phi)H` there. Factorial trace bounds, geometric radial-ratio bounds on compact positive annuli, and polynomial derivative weights justify all radial/angular differentiations used in the actual source. The modulus-polynomial bound plus the radial recurrence supplies a summable uniform radiation majorant, so outgoing radiation holds for the entire infinite field.

The polar division in `g/rho` is controlled algebraically, not by taking a quotient at a zero: `g/rho=(E*B-E B*)/(i A_r)` with `B=v_r-(u_r)*`. Entire exponential-type products and the antiderivative/Rodrigues argument supply factorial source coefficients.

Finding: checked; critical errors `[]`; gaps `[]`.

## 4. TAIL_PROOF: Lemma 2 and uniform radial derivatives

The reversed finite Hankel sum is an exact identity with coefficients `a_(l,s)=prod_(v<s)(1-v/l)/(1-v/(2l))`. Its estimate

`|a_(l,s)-1+s(s-1)/(4l)| <=10(1+s)^4/l^2`

has a valid two-range justification. For `s^2<=l`, the product remainder is bounded using the first two sums in the logarithmic/product expansion; for `s^2>l`, `0<=a<=1` and the fourth-power majorant suffice. The omitted terms `s>l` admit the same majorant with `a=0`. Summing the exponential moments gives a uniform `O(l^-2)` normalized remainder on `[a,b]`.

This is also a differentiable remainder estimate, rather than a derivative inferred from an O-symbol. Differentiation of `(-ir)^s` contributes at most `s/a`, and differentiation of the prefactor `exp(ir)` is harmless; the higher exponential moment is finite uniformly for `a<=r<=b<8`. Thus the derivative of the normalized remainder is `O(l^-2)` as well. Taking the appropriate real part of the normalized Hankel expression gives

`y_l=-B_l r^(-l-1)(1+r^2/(4l)+E_l(r))`, with `E_l,E_l'=O(l^-2)`.

For sufficiently large l its bracket is bounded away from zero. Direct logarithmic differentiation therefore yields

`lambda_l^0=y_l'/y_l=-(l+1)/r+r/(2l)+O(l^-2)`.

The corresponding Hankel logarithmic derivative has the same expansion; the imaginary part is the much smaller exact `sigma_l`. In particular adjacent degrees satisfy `lambda_(l+2)^0-lambda_l^0=-2/r+O(l^-2)`. For every n sufficiently large and every integer s>=1, the same uniform estimate gives

`|lambda_(n+2s)^0-lambda_n^0|<=C(s+1)`.

This proves the real-degree derivative input of N5/N15. The optional complex-degree arguments in `AUTHOR_NATIVE_BRIDGE_CLARIFICATIONS.md` are not required for it.

For l>=128, the strict uniform inequality `|j_l/h_l|<epsilon_l<1` excludes zeros of y on `0<r<=8`. Its negative small-r leading term fixes the sign on that connected interval. Hence high-degree Q is positive, and the strict ratio bound survives replacing |h| by |y|. The quotient expansion gives `Q_(l+2)/Q_l=c(1+O(l^-2))` and positive large-degree theta. None of these statements infer a sign from a modulus estimate alone.

Finding: checked; critical errors `[]`; gaps `[]`.

## 5. TAIL_PROOF: Propositions 3–4 and the sharp actual radiation component

The recurrence error relative to `f_(l-2)-f_l` is bounded by the bounded solution norm times `C(l+6)epsilon_(l-2)`. Dividing by the explicit leading factorial scale makes this smaller than every inverse power. Quotient expansion yields the displayed first-field coefficient with relative `1/l` correction and `O(l^-2)` remainder. Multiplication by `h_l(r)/h_l(a)` gives precisely `C_r=b a^2/(2r^3(1-c))` and `gamma_r=b^2/r`.

For the real-radial comparison, the exact identities are

`q-Q=-Q theta/(eta+i)`, `delta=2i Q theta/(1+eta^2)`.

They first give an absolute factorial-cubed difference by subtracting the comparison from the actual recurrence. The comparison has a nonzero factorial leading term, so the actual/comparison ratio tends to one superpolynomially. The leading term of the difference at l=j+2 is `p_j x_j^0`:

- `|f_j-f_j^0|/(|p_j x_j^0|)=O(j^-3)`;
- the remaining neighboring coefficient terms have relative size at most `O(j^-6)`;
- `p_j=-2i kappa_j theta_j/(1-c)(1+O(j^-2))` by the strict high-degree Q ratio and its second-order quotient expansion.

Consequently the **relative** `O(j^-2)` assertion in the sharp radiation term is justified. It is not being deduced solely from an absolute factorial-cubed bound. Rotating by `i^(j+2)` changes the leading `-i` correction into a positive imaginary component. The additional imaginary radial-transport term is smaller relative to that component by `O(l^-7)`, because `theta_l/theta_(l-2)=O(l^-4)`, `u_l^0/u_(l-2)^0=O(l^-2)`, and the dominant denominator contains a factor of l.

This supplies the actual-source relation

`V_(j+2)(r)=(a/r)^2 2 kappa_j theta_j U_j(r)/(1-c)(1+O(j^-2))`,

including its sign and strong relative error. It also supplies the six-power adjacent V ratio and exact actual transport `V_l(b)=Q_l V_l(a)(1+O(l^-7))`. These are statements about the unchanged forced solution, with only finitely many explicitly harmless low-degree exceptions.

Finding: checked; critical errors `[]`; gaps `[]`.

## 6. TAIL_PROOF Proposition 5; ACTUAL_SOURCE_PROOF Lemmas 0, 2–3: complete commutator

Differentiate before restricting to the walls. The incoming/outgoing split gives

`(2n+1)i^n(j_n'-lambda_n j_n)=-i(2n+1)i^n/(r^2 h_n)`.

Its conjugate must be subtracted from `v_r`, giving exactly the negative imaginary plane term in the ordinary Legendre B coefficient. With `lambda=zeta+i sigma`, `sigma=1/(r^2|h|^2)>0`, rotation by `i^n` uses the real factor `(-1)^s` for degree `n+2s`. Finally

`-i/conj(h_n)=(y_n-i j_n)/|h_n|^2`.

Thus the two real/imaginary formulas are exactly current N15b, including both signs on the diagonal, the sum `sigma_(n+2s)+sigma_n`, the full parity sum, and the plane terms `(2n+1)y_n sigma_n` and `-(2n+1)j_n sigma_n`. No outgoing multiplier is silently differentiated after imposing the wall conjugacy.

The weighted tail estimate from section 4 and the sharp U,V ratios justify the entire commutator sums. For the T estimate, the first V term is `(8n/r+O(1))V_(n+2)`, with the rest bounded by `Cn V_(n+4)`. At a, the sigma terms are exponentially smaller relative to `n V_(n+2)`, because they acquire a polynomial times `alpha^(2n)`. The real plane term at a has smaller base a<beta; hence `D_n(a)/U_n(a)=2 beta^2/(a n)(1+O(n^-1))`, the stronger nonzero estimate explicitly recalled by `NEW_AUTHOR_CLARIFICATIONS.md`.

At b, the exact cancellation of the first-order corrections in `j_n(b)y_n(b)` gives

`sigma_n(b)/theta_n=(2n+1)/b (1+O(n^-2))`.

Together with the relative `O(n^-2)` V relation established in section 5, the diagonal T term divided by `V_(n+2)(b)` is

`-2(1-c)(2n+1)^2/(c b)+O(1)`.

The other sigma tail is smaller relative to the unnormalized diagonal by `O(n^-3)` (`U_(n+2)/U_n=O(n^-2)` and one fewer exterior power of n). The plane term has the same relative bound since `j_n(b)/U_n(b)=O(n^-2)`. Thus these terms contribute only `O(n^-1)` after division by V_(n+2), within the claimed bounded remainder. Adding the full V tail proves

`T_n(b)/V_(n+2)(b)=-2(1-c)(2n+1)^2/(c b)+8n/b+O(1)`.

This bounded O(1) error is strong enough for the later n^2 cancellation. A weaker unspecified O(n) error would not suffice, but that is not what these source arguments deliver.

Finding: checked; critical errors `[]`; gaps `[]`.

## 7. NEW_AUTHOR_BRIDGE_REPAIR: S1, S3, and the low Q divisors

The literal second-derivative convention uses `eps^2 V/2`. Substitution into the wall Taylor equation gives the factor two in `g=2 Im(u v_r+v u_r)/(A_r rho)`. The zero azimuthal Fourier component of `F F_r/chi^2` is exactly `(u v_r+v u_r)/rho^2`, so the same actual g is used in the commutator. Its smooth polar extension is justified by the displayed Cartesian first-height expression.

At a, exact recurrence gives

`y2=-cos(a)(3/a^3+2/a)>0`,

`y3=-cos(a)(15/a^4+9/a^2-1)<0`.

The last bracket is less than `-97/256` since a>4. Thus `y4=(7/a)y3-y2<0`, and `y4/y3>7/a>1`. For l>=4, a negative pair with ratio >1 propagates because `(2l+1)/a-1/R_l>9/a-1>1`. This proves `y_l(a)<0` for all l>=3, together with the separate nonzero y2. The root identity already gives nonzero y1. Therefore **every** inner divisor for Q on `S_l'`, l>=1, is nonzero. No sign or nonvanishing of low-degree y_l(b) is required. The high-degree asymptotic and the finite head then give `|Q_l|<=M alpha^(l+1)` for all l>=1.

The determinant is a separate statement. The ground-state factorization for `Z=-r j1` gives nonnegativity on compactly supported functions and, by continuity of the left quadratic form and density, on H1_0. Raising the potential by `[l(l+1)-2]/r^2` gives strict positivity for l>=2. If the determinant vanished, the displayed Dirichlet function would have derivative `-1/a` at a, by the Wronskian, so it would be nonzero and contradict that strict inequality. This argument does not incorrectly infer an individual y divisor from determinant nonvanishing.

The scalar outgoing trace/QTAIL equivalence is explicitly scoped, and its first-mode compatibility follows from the actual shell flux. It is not invoked to decide actual QTAIL in this review. The proof does not treat the currently unresolved QTAIL decision as an input hypothesis for W.

Finding: checked; critical errors `[]`; gaps `[]`.

## 8. Native actual W and independent amplitude proof

The native W definition uses the actual complete V and T:

`W(z)=[-2V_b''(z)-a^2 T_b(z)/(b(1-c))]/A_b + a T_a(alpha z)/((1-c)A_a)`.

The independent amplitude's H satisfies `H(w)=W(-w)` exactly: `2 C_b b=a^2/(b(1-c))` and `2 C_a beta alpha^3=a/(1-c)`. This cross-check compares definitions and coefficients; the agreement is not itself a correctness premise.

The full angular conversion, derived from the finite Rodrigues polynomial, is

`[w^n]sum Z_l S_l=L_n sum_(s>=0)(n+1/2)_s Z_(n+2s)/s!`.

For V, the six-power adjacent ratio bounds every normalized shell s by `[K/(n+1)^5]^s/s!`; hence all nonleading shells cost relative `O(n^-5)`. For T, the shifted estimate gives a harmless factor `(1+2s)^2`, whose full exponential generating sum is still `O(n^-5)`. Eventual nonzero leading T coefficients at both radii justify this relative division. All low Taylor coefficients remain in the entire definitions.

Writing `A_n=(n+2)(n+1)v_(b,n+2)>0`, the exact Legendre leading-coefficient ratio is `(n+2)(n+1)L_(n+2)/L_n=(2n+1)(2n+3)`. The angular estimates and section 6 therefore give

`t_(a,n)/((n+2)(n+1)v_(a,n+2))=2/(a n)+O(n^-2)`,

`t_(b,n)/A_n=-2(1-c)/(c b)+2/(c b n)+O(n^-2)`.

In the latter formula, the inverse-n coefficient is the sum `2(1-c)/(c b)+2/b=2/(c b)`. Both portions are retained. The outer W numerator divided by A_n is consequently `-2/((1-c)n)+O(n^-2)`: the constant cancels, but the inverse-n term does not.

Actual radial transport yields `v_(b,n+2)/v_(a,n+2)=alpha^(n+3)(1+O(n^-1))`. It is used only on the inner contribution, already of size `1/n`; its coarser relative error therefore produces `O(n^-2)`. Combining both radii gives

`[z^n]W/A_n = 2/((1-c)n)[-1/A_b+alpha^-3/A_a]+O(n^-2)`

`= -Lambda/(b(1-c)n)+O(n^-2)`, with `Lambda=2[b/A_b-b^4/(a^3 A_a)]>0`.

Thus every sufficiently high W coefficient is negative. This conclusion depends on the actual forcing-fixed sharp V term, not an arbitrary member of the factorial-cubed class and not an altered finite head.

The explicit radiation coefficient gives `log V_n(b)=n log(b^3/8)-3 log(n!)+O(log n)`. Multiplication by L_n and the full relative angular factor gives `log v_(b,n)=n log(b^3/4)-3 log(n!)+O(log n)`. The shift and polynomial weights in the W formula preserve this exponential base, so

`log |[z^n]W|=n log(b^3/4)-3 log(n!)+O(log n)`.

This entails upper and lower polynomial weights around `(b^3/4)^n/(n!)^3`. The three-exponential diagonal majorant gives the upper type, while the eventual single negative sign and a saddle-sized single coefficient on the positive real ray give the matching lower type after subtracting the finite polynomial head. Hence W has exact order 1/3 and order-1/3 type `3(b^3/4)^(1/3)`. The independent amplitude's alternating sign formula is the same statement after reflection; its weaker at-most-order wording is consistent.

Finding: checked; critical errors `[]`; gaps `[]`.

## Scope, references, and reproducibility

The accepted subchain is derived from the provided real-degree series, recurrences, polynomial identities, norm estimates, and elementary convergent-series arguments. It uses no unverified external-paper theorem. The DLMF statements and complex-order Gamma/Bessel development present elsewhere in the read sources are optional for this boundary; their applicability is not promoted by this report. Standard Wronskian, Legendre, and factorial estimates used here have their relevant derivations in the provided sources or in this reconstruction.

No computation was needed for the analytic/sign reconstructions in this report. To reproduce the outstanding finite premise, the root must use the packet's unchanged exact `certify_blocks.py 02` with the permitted interpreter and inspect its interval arithmetic, full head block, all required denominators, tail comparison, stdout/stderr, and certificate binding. The root reported that its fresh complete certificate and exact-check outputs were byte-identical to the immutable reports; this report does not replace that separate audit.

Within this bounded analytic subchain there is no first unsupported implication. For the overall mathematical route, the one first open arrow remains the declared signed lower/cancellation decision for the **explicit complete** `Psi1=M1+R1` that survives the exact N2–N3 error. The W theorem does not decide that arrow, actual QTAIL, or either original physical alternative. This unresolved task is the stated scope of M101, not a defect in the scoped W or radial claims.

Structured findings: `critical_errors=[]`, `gaps=[]` for the import boundary reviewed here. Final global proof adjudication and JSON output remain the root's responsibility.

Terminal verdict: CHECKPOINT.
