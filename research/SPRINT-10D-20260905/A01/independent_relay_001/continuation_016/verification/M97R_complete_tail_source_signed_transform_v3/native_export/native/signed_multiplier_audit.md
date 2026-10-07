# Independent ordered audit: signed transforms and radial multipliers

RH_MODE=AUDIT_RH. Required mathematical role: gpt-6-astra/ultra; effective backend identity remains UNVERIFIED. History visibility: only the submitted current-run `prompt.md` and the required sequential-verification skill. No submitted source was executed. No previous verdict, numerical agreement, model consensus, or historical assertion is a premise.

Scope: `prompt.md` lines 7904–8522 (SIGNED_COMPLETE_PROOF), 8529–8656 (METHOD), 8663–8897 (ROOT_MULTIPLIER_CROSSCHECK_NOTE, Sections 1–7), 8904–8998 (ROOT_MULTIPLIER_CONTINUITY_CANDIDATE), together with the explicit stronger D clarification at lines 1600–1641. Upstream M02 solvability, actual-source estimates, exact certificates, and their provenance remain assigned to the root's independent reconstruction. This report contains no global verdict.

## Dependency boundary

The downstream conclusions need the actual, forced M02 solution and the following upstream facts, not merely a sequence with similar decay:

1. The wall equations and their differentiated commutator hold in every degree; the incident wave retains coefficient one.
2. Every needed low-degree radial denominator is defined, and `Q_l=y_l(b)/y_l(a)` satisfies `|Q_l|<=M alpha^(l+1)` and `Q_l=alpha^(l+1)(1+(b^2-a^2)/(4l)+O(l^-2))`.
3. The signed actual sequences have (4), (5), (6), and (7), including the leading signs, bounded O(1) remainder in the outer T ratio, and global factorial/factorial-cubed upper bounds.
4. In addition to the weak inner D bound displayed in signed (6), the combined packet explicitly imports `D_n(a)/U_n(a)=2 beta^2/(a n)(1+O(n^-1))` at lines 1600–1641. This nonzero leading term is needed for the *relative* Taylor estimate for d, although the weaker bound suffices for parts of Proposition 6.
5. The actual radial series permit differentiation and wall restriction in the stated order.

The local audit below finds no additional critical error or gap after these dependencies are supplied. This statement does not verify those dependencies or the submitted computational logs.

## Ordered checks

### Definitions and Lemma 0, lines 7924–8098

- The normalization `L_l=(2l-1)!!/l!` is the leading coefficient of the Legendre polynomial normalized at 1. All rotations retain the original fields rather than identifying U or V with a physical total field.
- The finite identity `(1-t^2)P_l''=-l(l-1)P_l+2 sum_(j<=l-2,parity)(2j+1)P_j` is consistent with the Legendre equation and the derivative expansion. It retains low-degree terms.
- Equation (8), its bounded inverse, the exact low-head certificates, the reversed Hankel asymptotics, and the claimed error estimates (3)–(7) require the root's upstream reconstruction. The signed proof identifies those dependencies instead of replacing them by a previous verdict.
- The quotient algebra in lines 8062–8065 is exact. Writing the real ratios at a and b as eta and eta-theta gives `q-Q=-Q theta/(eta+i)` and `q-conj(q)=2i Q theta/(1+eta^2)`.
- The real and imaginary signs in (9) can be checked directly without an asymptotic premise. Put `k_l=h_l'/h_l=zeta_l+i sigma_l`. The differentiated wall identity gives the diagonal `-2i n(n-1)sigma_n (U_n+i V_n)` and the tail factor `(zeta_j-zeta_n)+i(sigma_j+sigma_n)`, with rotation `(-1)^((j-n)/2)`. The Wronskian gives `j_n'-zeta_n j_n=-y_n sigma_n`. Taking real and imaginary parts yields exactly (9), including both incident terms.
- The uses of (9) to obtain the sharp D and T asymptotics remain actual-source dependencies. In particular an O(j) remainder in outer T would not suffice; the displayed O(1) is material.
- Conditional on factorial wall coefficients, the compact-annulus Hankel ratio and polynomial derivative factors justify normal convergence and radial differentiation. No interior-radius numerical evaluation is needed for this implication.

### Lemma 1, lines 8100–8158

- In Rodrigues' expansion, the Legendre sign cancels the factor `i^(-2s)`. Thus S_l has real nonnegative coefficients.
- Substituting `l=n+2s` in that exact polynomial formula gives `[w^n]S_(n+2s)/L_n=(n+1/2)_s/s!`. Formula (10) consequently includes every internal shell; its n=0 and n=1 coefficients need not vanish.
- The absolute factorial bounds and the polynomial estimate `|S_l(w)| <= (|w|+sqrt(1+|w|^2))^l` justify changing summation order on each compact set. Together with (4) and the D comparisons, they give type at most gamma_r for F_U,F_D. The V,T factorial-cubed bounds give `C exp(C |w|^(1/3))`; optimizing Cauchy estimates yields factorial-cubed Taylor bounds, with polynomial factors absorbed by the exponential constant.
- For U, the exact ratio of double factorials gives a uniform bound proportional to `(gamma_r^2/4)^s/(n-1/2)_(2s)`. The s=1 contribution is `gamma_r^2/(4n)+O(n^-2)`.
- The claimed cancellation is exact for every s>=1: `(n+1/2)_s/(n-1/2)_(2s) = 1/((n-1/2)(n+s+1/2)_(s-1)) <= (n-1/2)^(-s)`. The s>=2 tail is therefore O(n^-2) without a finite-s restriction.
- The weaker signed display `D_n(a)/U_n(a)=O(1/n)` alone would not prove a relative d estimate. The explicit clarification at lines 1600–1641 imports the stronger asymptotic with nonzero leading term. It supplies the eventual D denominator and bounds the inner D ratio by the U ratio times `n/(n+2s)<=1`. At b the nonzero constant in (6) supplies a bounded factor. Thus the stated relative O(1/n) estimate follows in the combined packet.
- From (5),(6), both V and T have eventual nonzero leading terms and consecutive two-degree ratios bounded by `C n^-6`. In the shell product each factor `(n+1/2+h)/(n+2h)^6` is bounded by `C n^-5`, so the entire s>=1 tail is bounded by `sum (C/n^5)^s/s!`. This verifies the relative O(n^-5) bounds, including unbounded s.

### Lemma 2, lines 8160–8193

- The chain rule gives `E(iw)=-(F_U''(w)+i F_V''(w))`; the minus sign is essential. The rotated commutator is `B(iw)=F_D(w)+i F_T(w)`.
- Coefficient conjugation in t gives the displayed reflected expressions at -w, with imaginary parts conjugated. Expanding both products in (1), then taking the even part, cancels the real-real and imaginary-imaginary terms. The four surviving terms give (12) with factor `1/A_r`, not an extra factor one-half.
- Taylor convolution for even n gives the two identical contributions from each reflected pair. In the U''T product use indices q+2 and m-2. Since `q=n+2-m` has the same parity as m, all signs are `(-1)^m`. This yields (13),(14), with m=2 through n+2 and no endpoint term.
- `P_l'(iw)=i^(l-1)S_l'(w)`. Odd l are exactly the even w sector, so the spectral identity is for the stated quotient g/rho and preserves its phases.

### Lemma 3, lines 8195–8273

- Differentiating the rotated Legendre equation gives `L S_l'=l(l+1) S_l'`; direct action on w^N gives diagonal `(N+1)(N+2)` and lower entry `N(N-1)`.
- On each finite parity space, the nodes are distinct and the eigenvectors form a triangular basis. Polynomial interpolation of the finitely specified Q values, followed by the bidiagonal matrix identity, gives the path product `N!/(N-2j)!` and the ordinary divided difference. This proves (16) without an interpolation of Bessel functions in their order.
- For nodes indexed by h,k, the difference is exactly `2|h-k|(2n+2h+2k+3)`. Its lower bound `(4n+10)|h-k|` holds for all distinct nonnegative h,k. The barycentric denominators are therefore bounded below by `(4n+10)^j h!(j-h)!`.
- The upper bound `|Q_(n+2h+1)|<=M alpha^(n+2+2h)` produces the binomial sum `(1+alpha^2)^j/j!`, hence (18).
- Inserting the Taylor bound into (17) leaves `(alpha T)^n/n!` times `exp(T^2(1+alpha^2)/(4n+10))`. Since `0<alpha<1`, this factor is at most `exp(T^2/5)`. Summing in n proves normal absolute convergence and (19).
- The infinite spectral identification is justified: weighted derivative-Legendre orthogonality gives factor `(2l+1)/(2l(l+1))`; Taylor polynomials with the uniform factorial coefficient bound have spectral coefficients bounded by a common factorial sequence, obtained either by the displayed antiderivative/Rodrigues argument or by the fully expanded Taylor-remainder argument in the later cross-check note. Multiplication by Q preserves normal convergence. Thus the polynomial limits agree in Taylor and spectral coordinates.
- For multiplier `alpha^(l+1)`, the degree-two formula is `alpha^4 w^2+(alpha^4-alpha^2)/5`, since the node difference lambda_3-lambda_1 is 10 and the path product is 2. Exact dilation is therefore indeed false.

### Lemma 4, lines 8275–8337

- Formula (21) is the coefficient version of (17), applied to the whole even source. All product coefficients and radial sums converge absolutely before signed cancellation.
- F_U,F_D have type at most gamma_r and F_V,F_T have zero type on the order-one scale. Products therefore have type at most gamma_r. Applying the radial contraction gives type at most `alpha gamma_a=b`; the outer source has `gamma_b=b` as well.
- Removing odd spectral degrees l<129 removes only a polynomial of degree at most 126. The quotient and phase conventions agree with the previously checked spectral identity.
- Conditional on a,b being the consecutive first two roots, `r j_1(r)` has a fixed sign in the open interval and solves the stated radial equation. Its ground-state identity gives the nonnegative Dirichlet quadratic form. Increasing 2 to l(l+1), l>=2, makes it strictly positive; a zero Dirichlet determinant would contradict it. This validates the analytic nonzero-denominator argument for the QTAIL coefficient at these degrees, independently of the different low y_l(a) premise.
- Rapidity of `s_l h_l(a)`, the factorial j bound, the Q bound, and the lower modulus bound for h_l(a) give (24). Polynomial factors in l are absorbed by its arbitrary rapid weight.
- The double-factorial product is comparable to `4^l (l!)^2`. The rotated Legendre derivative contributes at most a polynomial factor in l times `(R+sqrt(1+R^2))^l`; hence the exponential scale is `2 sqrt(ab R/2)=sqrt(2ab R)`. This verifies (22), including its constant, rather than merely an unspecified order-one-half estimate.
- Cauchy's estimate on radii proportional to n^2 implies `|n!k_n|^(1/n)->0` under (22). For a finite-type entire function, the same optimization with R=n/T and Stirling bounds proves that `limsup |n!k_n|^(1/n)` is exactly its ordinary exponential type. Restriction to even n is harmless because the odd coefficients vanish.
- The Borel equivalence is valid in both directions. Zero coefficient-root limsup makes the Laurent series converge on every punctured-plane compact annulus. Conversely a single-valued holomorphic continuation over the punctured plane, agreeing with the original germ near infinity, admits Cauchy coefficient bounds on every circle of radius r>0; thus the coefficient-root limsup is <=r for all r>0 and is zero. No claimed continuation is used as a premise.

### Theorem 5, lines 8339–8398

- Inserting (14) into (21) and fixing m gives exactly the lower radial index `max(0,ceil((m-n-2)/2))`; the outer term occurs only when m<=n+2. Formulae (25),(26) preserve all original lower shells and radial indices.
- In (28), the first product is bounded using `v_m<=C K^m/(m!)^3` and `d_q<=C T^q/q!`. Since k=m+q-2, the remaining factorial is `binom(k+2,m)/(m!)^2`, times bounded/polynomial factors absorbed by H^k.
- For the second product, cancellation of `(q+2)(q+1)` against `(q+2)!` leaves q!, while replacing `(m-2)!` by m! costs only `[m(m-1)]^3`. This is a polynomial in k+2 and is again absorbed by increasing H. A single enlarged constant covers k=0 and other finite edge cases.
- In the overflow range m>n+2, `(m!)^-2<=((n+3)!)^-2`. Summing over m is bounded by `2^(k+2)`. The remaining radial series, after (18), is the displayed exponential series with argument at most a fixed constant independent of n.
- Dividing the resulting A_n bound by n! gives `C K^n/(n!)^3`. The unrestricted version of the same bound proves absolute convergence of the reindexing, rather than assuming it. Subtracting the entire overflow from Psi proves the central series is entire.
- The normalized overflow coefficients have root limsup zero. Triangle inequalities in both directions therefore preserve any strictly positive root limsup of the central/full sequences. This reduction applies to the positive exponential-type test; the text correctly does not drop overflow from a proposed positive QTAIL estimate.

### Proposition 6, lines 8400–8474

- From (4),(10),(11), `u_q` is `C gamma^(q-2)(2q-1)/q!` times `1+O(1/q)` with the displayed first correction. Taking a two-degree ratio gives (30); bounded O(q^-2) remainders are already sufficient for its relative error.
- The exact leading-Legendre ratio is `L_(m-2)/L_m=m(m-1)/((2m-1)(2m-3))`. The relative O(m^-5) Taylor estimates for t and v give (31).
- At a, after division by `m(m-1)v_m u_q`, the T term is `2 beta^2/(a m)+O(m^-2+q^-1)` and d_q/u_q is O(q^-1). Subtraction gives the first negative expression in (32).
- At b, divide `-2(1-c)(2m-3)^2/(cb)+8m/b+O(1)` by `(2m-1)(2m-3)` and multiply by b^2. The result is `-2b(1-c)/c+2b/(cm)+O(m^-2+q^-1)`. Subtracting it from d_q/u_q cancels the constant and leaves `-2b/(cm)`, as claimed. This calculation specifically uses the bounded outer T error.
- The Taylor transports in (33) follow from (7) and the internal-shell estimates. Since m+q=n+2, the powers in `Q_m Q_q/Q_(n+1)` leave alpha^2. The remaining errors are uniform O(m^-1+q^-1).
- Consequently the j=0 part of M_n(m), divided by `Q_(n+1)W_n(m)`, has leading coefficient `-2b/A_b+2 beta^2/(a A_a)=-Lambda`. Its sign and both powers of the radii agree with (29).
- For every j>=1, the inner D bound is O(1/(q+2j)), the differentiated u ratio is bounded, and the normalized t term is O(1/m). With m<=n/2 and q=n+2-m>=n/2, these yield the absolute J bound in line 8456 uniformly in j.
- Positivity and the two-sided large-degree u estimate give `u_(q+2j)/u_q <= C beta^(2j)((q+2j+1)/(q+1)) q!/(q+2j)!` for all j. The factorial quotient in line 8464 equals a product of `(n+h)/(q+h)`, each at most n/q<=2, giving the claimed 4^j bound.
- After (18) and the lower comparison for Q_(n+1), the complete j>=1 tail is bounded by `(C/m) sum_(j>=1)(C0/n)^j(1+2j/q)/j!=O(1/(mn))`. This proves the stated uniform remainder without dropping any unbounded radial index.
- On a window `delta n^(1/3)<=m<=C n^(1/3)`, the leading Lambda/m dominates `O(m^-2+q^-1)`. Eventual positivity of u,v,Q and `A_a<0<A_b` gives M_n(m)<0. The factor (-1)^m remains in the sum, so this supplies no signed lower bound.

### First open arrow and METHOD, lines 8476–8656

- The text explicitly leaves (35) unproved and does not promote a single negative matched amplitude or an unsigned maximum to a lower bound for the alternating sum.
- The auxiliary sequence has positive coefficients, has the claimed all-orders coefficient asymptotics, and satisfies the exact displayed identity at -x. For n=floor(x), Stirling's estimate gives logarithm at least `x-sqrt(x)-O(log x)`. The example correctly disproves the general inference from all-orders coefficient asymptotics to signed-transform growth; it is not presented as the actual source.
- METHOD restates the checked exact transforms, uniform bounds, and scope restrictions. Its numerical values and execution provenance are reports of computations requiring root verification; no numerical table is used here as an infinite proof premise.
- The proposed sectorial continuation method is labeled a future attack, with denominator and homogeneous-component work still required. It is not an unstated assumption.

### ROOT_MULTIPLIER_CROSSCHECK_NOTE Sections 1–3, lines 8663–8759

- The bidiagonal matrix induction uses the exact identity `(xp)[d_0,...,d_j]=d_j p[d_0,...,d_j]+p[d_0,...,d_(j-1)]`. It proves (B), hence (C), for arbitrary finite complex multiplier values.
- The minimum same-parity node spacing is 10. The barycentric sum is `M 2^j/(10^j j!)=M/(5^j j!)`, including j=0. The sharp j=1 example q_1=-1,q_3=1 gives exactly `T_q w^2=w^2+2/5`.
- The absolute Taylor double sum reindexes n=h+2j and factors into two exponential series. Its compact uniform majorant proves an entire extension independent of the chosen admissible coefficient bound.
- E_sigma is a weighted l1 space, its polynomials are dense, and its norm bounds point evaluation. Applying (C),(D) to a monomial gives its output E_sigma norm at most `M exp(sigma^2/5)` times the input weight. Completion gives the stated unique bounded operator, with consistent extensions across sigma.
- The note correctly distinguishes this l1 density from the larger coefficient-supremum class. In the latter, the displayed double series is explicitly defined and continuous to compact convergence; uniqueness by polynomial density is not asserted in that supremum norm.
- Every finite-type entire function belongs to E_sigma for sigma strictly above its type: Cauchy optimization and the elementary upper Stirling bound leave a sqrt(n) factor, absorbed using an intermediate type parameter, and the remaining geometric series is summable. Hence a bounded spectral multiplier does not increase finite exponential type.

### Sections 4–5, lines 8761–8819

- Differentiating the exact positive polynomial formula gives the displayed norm contributions. The leading contribution is `(2l-1)!! sigma^(-(l-1))`; the ratio identity cancels each even factor from the denominator and equals `sigma^(2s)/s! product_(v<s)1/(2(2l-2v-1))`. All allowed denominators are positive and the exponential upper bound follows.
- The elementary inequality `(2l-1)!!<=2^l l!` makes the spectral partial sums absolutely summable in E_sigma whenever sigma>2K and `|g_l|<=C K^l/l!`. The same holds after a bounded multiplier, so norm continuity identifies the Taylor extension with the infinite spectral prescription.
- The physical convention is explicit: the entire object is g_r/rho, and its rotated coefficient is `i^(l-1)g_(r,l)`. Multiplication by this phase commutes with the diagonal operator and preserves absolute norms.
- The derivative-order d=0 or d=2 norm formula follows by the same cancellation of the output factorial. Conditional on upstream factorial bounds, the rotated E and B series are finite type, with the finitely many exceptional low degrees treated separately.
- The product bound `||fh||_(s+t)<=||f||_s||h||_t` follows from `binom(m+n,m)s^m t^n/(s+t)^(m+n)<=1`; coefficient conjugation and w-reflection preserve the required norms.
- Weighted derivative-Legendre orthogonality gives the coefficient formula. Subtracting the Taylor polynomial of degree l-2 leaves remainder at most `C exp(s)s^(l-1)/(l-1)!` on [-1,1]. The derivative bound `|P_l'|<=l(l+1)/2` then gives exactly `(2l+1)C exp(s)s^(l-1)/(3(l-1)!)`.
- The polynomial factor is absorbed by any K>s. The resulting normally convergent series agrees with F on the interval by weighted polynomial density and hence everywhere by the identity theorem. This supplies the spectral-class implication conditional only on the stated upstream factorial estimates.

### Sections 6–7, lines 8821–8897

- Section 6's finite execution counts and file hashes are computational provenance to be checked by the root; the finite checks are expressly diagnostics, while Sections 1–5 provide the general argument.
- For a decaying multiplier, the smallest index h+1 in a monomial's node set bounds all q values by `M alpha^(h+2)`. The old barycentric argument gives (M), the entire majorant (K), and the monomial norm ratio `M alpha^2 sigma^(2j)/(5^j j!)`. Summation proves the bounded map `E_sigma -> E_(alpha sigma)` in (J).
- If the lower bound holds only for l>=L, setting r_l=0 below L and r_l=1/q_l above it avoids every head zero. Its allowed magnitude is largest at the largest index n+1, which gives (N). This is a new explicit estimate, not an incorrect invocation of the bounded-multiplier theorem for an unbounded sequence.
- In the reciprocal norm calculation, putting n=h+2j leaves factor `m^(-1)alpha^(-2)(eta^2/alpha^2)^j/(5^j j!)`. This proves (O) and the type upper bound for T_r.
- The composition on polynomials is `T_r T_q=I-H`, where H is the finite head spectral projection. The bounds in (J),(O), with eta=alpha sigma, permit extension of the identity by polynomial density in E_sigma. H is bounded by the original bounded-multiplier result and has a closed finite-dimensional polynomial range.
- Removing a finite polynomial preserves positive finite exponential type. Applying the reciprocal type bound to `f-Hf=T_r T_q f` gives the reverse inequality and hence exact type `alpha tau`. Finite head zeros are fully allowed; if L=1, the symmetric polynomial identity and the same norm bounds give the two-sided inverse.
- No positivity or phase regularity is needed for this global maximum-modulus type statement. The note correctly does not infer an indicator on a specified ray or a lower bound for the difference of two functions with matching type.

### ROOT_MULTIPLIER_CONTINUITY_CANDIDATE, lines 8904–8998

- Its finite triangular formula, barycentric bound, absolute double series, and finite-type coefficient estimate agree with the independently checked calculations above.
- The initial caution that an infinite spectral prescription needs a separate approximation/identification step is mathematically appropriate. Its appended E_sigma estimate supplies that step for factorial Legendre coefficients, including the correct allowed derivative indices.
- The appended argument requires only continuity from E_sigma convergence to compact convergence, which follows directly from the absolute bound with C replaced by the Taylor l1 norm. Applying it to Legendre partial sums identifies the operator. The stronger E_sigma operator bound in the preceding note also validates it.
- Statements about previously missing low denominators are historical annotations, not imported premises. The current combined proof still requires the root's fresh low-denominator verification. The candidate itself does not claim the later exact contraction result or the unresolved nonlinear lower bound.

## Findings and first open arrow

Local critical errors detected: none.

Local reasoning gaps detected after the explicitly identified upstream premises: none.

First upstream dependency requiring the root's proof/computation reconstruction in this assigned text: Lemma 0's assertion at lines 7960–7961 that the forced infinite M02 system has the stated unique bounded factorial solution and reconstructs the wall equations in every degree. The asymptotic and certificate assertions following it are also material, as listed in the dependency boundary; this report neither accepts them on authority nor labels them false.

First intentionally unproved mathematical arrow after the downstream reductions: equation (35), namely positive root limsup of the exact complete central alternating sum. The local matched-amplitude sign does not prove it. Its absence is expressly scoped as open and is not a defect in the conditional transform/multiplier results audited here.

No claim is made about QTAIL, QTAIL4, the original obstacle alternatives, or completion of the full mathematical target. No terminal lane or global verification verdict is issued by this sub-audit.

## Reproducibility

Read the indicated ranges of the current submitted packet in textual order, then reproduce the finite symbolic identities and the explicitly given infinite majorants in this report. No submitted executable, mathematical library installation, runtime substitution, network retrieval, or model-backed helper was used in this audit. Source execution and certificate reconstruction remain with the root under its current recovery boundary.
