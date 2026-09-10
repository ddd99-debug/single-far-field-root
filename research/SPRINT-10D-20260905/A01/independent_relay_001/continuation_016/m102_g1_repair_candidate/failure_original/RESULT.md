# M102 independent verification report

Terminal verdict: **AUDIT_FAILED**

Run: 20260910T202711Z_8c6b5b5e8066. RH_MODE=AUDIT_RH. Strict proof-packet verdict: wrong.

The exhaustive submission has one unresolved evidence gap, M102-G1, concerning the exact historical all-orders example asserted in native/PROOF_BOREL.md Section 7. Its moments are not defined in the supplied 148 files. No unresolved error was found in K1–K17, T1–T5, the B1–B19 dependency chain with the operative E1–E7 supplement, the two independent abstract theorems, or the two supplied scalar counterexamples. This finding does not refute B17.

## Scope, hypotheses and authority

The explicit source was preserved: a,b are the first two positive j1 roots; alpha=a/b and c=alpha^2; all actual low Q_l, the s_l denominator, N/e/B/P/J coefficients, the 130/132 cutoffs, both reflections, and Q diagonal on S_l' remain. Q0 on S_l is a different auxiliary operator. The comparison, radiation and commutator tails were not replaced by a finite truncation or a freely chosen source.

Strong-class membership means one polynomial and one entire kernel for every fixed positive cutoff, with an actual O_T(exp(-Tn)) error. Constants and thresholds may depend on T. It does not mean global positive-axis Laplace integrability. Angular and algebra operations use precisely their stated fixed parameters and degrees. The angular theorem's (n+1)_(2s) denominator was not identified with the native (n+3/2)_(2s) normalization.

The B19 conclusion is conditional and universal for every entire E satisfying its complete coefficient envelope. Even-degree realization is asserted only when E is even. A particular unreduced forced solution, the old M02 inverse, its existence and error identity, and either physical inverse-obstacle alternative are outside this acceptance. No such assertion was imported.

The current proof and supplied restored sources were the mathematical input. Old author/verifier labels, model agreement, hashes and finite diagnostics were not proof premises. All mathematical helpers were explicitly requested as gpt-6-astra/ultra and confined to assigned portions of this packet. No outside private source path, previous verification result, Git branch, control state or Goal was used or changed.

## First unsupported assertion and required repair

**M102-G1 — native/PROOF_BOREL.md, Section 7, first paragraph, line 250.** Its duplicate is native/blueprint.md line 629; native/ADVERSE_CHECKS.md item 4 also refers to the same historical example.

The paragraph asserts that the staged alternating flat moment has a generating function singular at -1, and that its nonalternating flat moment has an explicit exp(-3sqrt(n)) lower bound. The original moment definitions and all_orders proof are absent from the 148 selected source files. SOURCE_BINDINGS.json supplies historical paths and hashes, not the missing mathematical definitions. Restoration was complete; this is not a decoder omission.

The two conditional obstructions are valid. A finite positive-real Mellin representation plus exponentially bounded error gives an ordinary generating function holomorphic near -1: the integral's geometric denominator 1-z exp(-s) is uniformly nonzero there, the polynomial symbol contributes a rational function with possible pole only at 1, and the error series has radius greater than 1. Also exp(-3sqrt(n)) cannot obey a fixed O(exp(-Tn)) bound, because exp(Tn-3sqrt(n)) is unbounded. Neither argument establishes the asserted properties of the undefined exact historical moments.

This is **missing evidence**, not a finding that those properties are false. Section 7 has no role in the displayed derivation of B17 from B3, B4, B14 and B16. The user nevertheless required all original native mathematical claims to be checked. The unresolved instance-specific assertions therefore prevent exhaustive acceptance.

Exactly one first open arrow for this submission is: **the original byte-bound moment definitions and their complete arguments imply the two Section 7 properties**. Supply that original mathematical content within the permitted packet and verify both claims. Alternatively, expressly retract those historical-instance assertions and revise the acceptance scope. The present audit has not made that scope change or substituted another example.

## Sequential verification of the explicit source

### K1–K8: actual scalar calculus and integer Bessel membership

The finite-product triangle, polynomial integration-by-parts boundary terms, larger-cutoff absorption of powers of n, fixed shifts, reciprocal polynomial kernels, entire Volterra resolvent and uniqueness by the first nonzero Taylor jet all check. Actual finite sequence changes remain in exact error terms.

The complete falling half-integer series matches cos(r) and cos(r)+r sin(r) at n=0,1 and obeys the defining normalized y recurrence. The j series uses the exact double-factorial conversion. For k>=floor(n/2), the factor (k+1)|n-1/2-k| is at least n/4, including the sign-changing denominator crossing and all subsequent indices. This proves the K6 whole-tail bound at n>=128, r<=8; its logarithm is -n log(n)+O(n).

The falling beta integral is used only for retained terms where its hypotheses hold. The discarded interval and extended compact kernel tail are estimated separately. The Jacobian t=exp(-s) gives precisely K7 and K8. Their one entire kernel works at every fixed cutoff, without integrating the rapidly growing K7 kernel to infinity.

### K9–K17: every shift, coefficient and angular shell

K11's rational cancellation and factor count are exact. Fixed polynomial multipliers generate finitely many boundary polynomials; all other differentiated simplex kernels have factorial compact majorants. Operative E1 supplies the real-axis all-s Laplace moment bound. At input cutoff U>2T, removing exp(-nU/2) controls the entire complementary convolution region u+v>U. It also controls all rational tails and shifted sequence errors before summation. Cutting the single summed entire kernel back to T gives the required exact exponent T.

The first-root brackets 4<a<9/2 and 77/10<b<8 follow from the defining trigonometric function and its monotonicity on consecutive half-periods; the exact rational bracket diagnostic agrees. At a, y0,y1,y2 are positive, y3 is negative, and the subsequent ratio recurrence proves every low and high y_l(a) is nonzero. The K6 bound 0.99<=B_n<=1.3 and alpha<3/5 give Q_(n+2)/Q_n<3/4, so all required high s_n are negative. A_a=cos(a)<0<A_b=cos(b).

Every finite coefficient product has the stated positive scales: comparison gamma_r and c gamma_r, and radiation c^j b^4/r for j=0,1,2 at r=a,b. Sigma outside a tail, sigma inside the cubic tail, the plane term and the full lambda commutator are accounted for.

The exact Taylor conversion is L_n times the complete sum with (n+1/2)_s/s!, L_n=(2n-1)!!/n!. The pi/4 and 4^(-n) gamma conversion constants in K16 check. The output radiation scale is c^j b^4/(4r), and fixed derivatives preserve the class by exact shifts and gamma recurrences. These estimates also prove normal convergence of all required entire sums and derivatives.

### T1–T5: signs, finite defects and the two diagonal bases

The summation-by-parts sign in T1 is correct; the adjacent forcing sum retains A_n/2. T2's positive Ne/(2s^2) term produces exactly twice the e*phi term. Summing the recurrence pair cancels the entire e*phi tail and leaves the displayed plane and boundary contributions.

The rotated Legendre operator coefficient identity yields T3, both transport signs in T4, and the commutator/anticommutator formulas with their projections in T5. The low-degree defects are actual fixed polynomials. They are not free data. The endpoint identities do not permit differentiation with both wall-dependent coefficients fixed; the supplied interpolation counterexample correctly rejects that shortcut.

### B1–B10 and E1–E6: full Borel and radial estimates

The Fourier/Gaussian I0 estimate and the complete double-beta endpoint calculation give B1's constant 1/(2sqrt(pi)) and power lambda^(-3/2), with the stated branch and closed-sector uniformity. Fixed derivatives are justified by analytic Cauchy estimates. In B3 the finite kernel costs one inverse lambda, and a sufficiently deep fixed cutoff makes every scalar error exponentially smaller. Finite entries are retained in this estimate.

B4 is an absolutely convergent double-series rearrangement in the exterior disk. B5 retains every derivative subtraction polynomial. B6's rescaled phase f(v) has logarithmic derivative -1/(2sqrt(1+v^2))-v/(1+v^2), as written in E3. Thus local carrier loss has width y^(3/2), while the remote interval has a fixed exponential gap. Simultaneous positive radiation-scale losses and all cutoff errors are controlled on the whole compact parameter region.

B7 follows from the exact divided differences at (n+2h+1)(n+2h+2), the finite beta identity and the entire all-j Cauchy majorant. E2 identifies this extension with the actual S_l' spectral action. B8 treats u>=1/2 using the complete factorial j sum and bounded derivative subtractions. Near u=0 it keeps the derivative expression unsplit and uses its convergent real Laplace integral.

The operative E4 continuation region is the intersection Re(zeta)>A0*t_max/2 and |zeta|>gamma*t_max. It contains the tangential exterior path and connects to the initial Laplace half-plane. The superseded draft and the exact domain-precision diff were retained and distinguished.

B9's exp(s) factor is necessary and correct. Its exact eigenvalue remainder includes every low mode. The all-degree divided-difference bound gives type at most rho*gamma, so the spectral cutoff remainder has strictly smaller type. E5 extends B10 to the actual products and compact comparison/radiation parameter integrals needed for E_a.

### B11–B19 and E7: the complete main term and residual

B11's comma denotes multiplication: (a/r)^2 times 2*kappa_n*theta_n*U_n/(1-c). The dominant -P_n*u_n term, all neighbors and transport yield the stated relative O(n^-2) expansion. The latter is needed before the degree-two diagonal normalization in B12. At b the 1/n terms in j_n*y_n cancel. The full diagonal and first lambda tail, after exact angular conversion, give the coefficient 2/(c*b*n); at a the retained term is 2/(a*n). Subsequent angular shells are relatively O(n^-5).

Independent reconstruction gives the spectral normalized coefficient 128*a^4*l^10/[b^10*r*(1-c)^2], the Taylor coefficient 16*pi*a^4*n^9/[b^10*r*(1-c)^2], and after two derivatives h_r=pi*a^4/[b^2*r^3*(1-c)^2]. At b this is the positive h in B13. The degree-five W1 coefficient cancels exactly; the degree-four coefficient is h*kappa with kappa=2*(-1/A_b+alpha^(-3)/A_a)/(1-c)<0. The inner term and transport factor are retained.

B15 correctly identifies the actual comparison polynomial degrees; no lower polynomial, kernel, smaller carrier or cutoff error is deleted. E_b and Q E_a have Borel upper O(H5). The complete (Q-D_alpha)L_a term is O(y^(1/2)H5), since L_a contains w times the degree-four inner T. This proves the stated full R1 upper O(H5).

Differentiating delta^(-1)*lambda^(5/2)*exp(2lambda) with the negative Borel derivative gives the positive leading factor delta^(-2)*lambda^(7/2)*exp(2lambda). The signed constant is h*kappa/(2sqrt(pi)); its magnitude is comparable to H5/y. The complete R1 is relatively O(y), and the differentiated scalar expansion contributes O(sqrt(y)). Reflections are included. The B18 logarithmic constant sqrt(b^3/2) therefore follows on y>0.

For B19 enlarge D to a nonnegative integer, put a0=log(|b+iy|/b), and maximize K*x^(1/7)-a0*x/2. The resulting full coefficient sum has logarithm O(y^(-1/3)), strictly below B18's y^(-1/2). The factorial limsup is b by the exterior Borel obstruction and the upper type bound. No evenness assumption is imposed on an arbitrary E.

## Corrected historical error

native/ADVERSE_CHECKS.md item 12 literally says the finite-head poles are bounded. That is false for a radiation head:
B(w^M exp(bw))(b+iy)=M!/(iy)^(M+1).

The user explicitly rejected that sentence as a current premise and supplied E6. E6 correctly distinguishes finite spectral output polynomials, derivative subtraction polynomials and radiation-head poles. Each fixed-order pole is absorbed by the positive exponential H estimates. B3 retains radiation heads, and B8 keeps its low-u subtraction unsplit. This resolves the relevant B3/B8/B16/B17 obligation. The original native wording was not retroactively treated as correct and is preserved in failed_checks with its resolution.

## Independent abstract theorems and counterexamples

The angular review checked all seven proof sections and ten counterattacks. The rational measure factorization has 5s denominator factors, total variation O(s^(1/2)), denominator L1 norm s!/((2s)!)^3, the exact initial jets, and the finite nonzero Q_s corrections. Complete L1 and compact factorial bounds justify a single entire output kernel and all-s O_T(exp(-Tn)) errors for the original series.

The algebra review checked all nine sections, seven statement items and eight counterattacks. It verifies all boundary terms, larger-cutoff polynomial losses, positive and negative fixed shifts, exact inverse-power kernels, the entire unique Volterra resolvent, actual eventual reciprocal estimates, fixed Laurent normalization and unique pairs. The zero-pair ideal and nonstrong reciprocal boundary are valid. The exact abstract normalization is not an unlisted infinite closure theorem. Detailed deductions appear in abstract_closure/statement_checks.json.

The negative-germ review checked the actual ratio w_n/a_n, complete heads, the one common short-cutoff kernel, all inverse powers, order/type, V''=A, the full torus bound, J integral, and both reflected terms. q>1/8 gives the strict 3*q^(1/3)-3/2 gap on the whole eventual ray. The author review's extra inverse-Euler and finite-cutoff identities were checked directly.

The tangential review checked the complete P=K=1 representation, both signs of y, all Mellin and Borel rearrangements, root-choice independence, the imaginary I0 bound, full reflections, finite poles and the complex relative main term. Its larger constant is 2*exp(-T/2)*sqrt(tau). The complementary T>log(2) bound and the failure of this example's prescribed kernel at deeper cutoffs are both correctly scoped. Neither counterexample refutes strong all-T closure or supplies an actual physical source result. Detailed deductions appear in counterexamples/AUDIT.json.

## References and source applicability

The required search order was followed for explicit external special-function references: full-statement arXiv theorem search first, then live primary DLMF comparison after no matching returned theorem. No unrelated arXiv hit was accepted.

The exact spherical recurrence, derivative and Wronskian formulas use the same integer j_n,y_n conventions and positive nonzero radial arguments; the needed y divisors were independently checked. See [DLMF recurrence](https://dlmf.nist.gov/10.51.E1), [derivative](https://dlmf.nist.gov/10.51.E2), [Wronskian](https://dlmf.nist.gov/10.50.E1) and [base functions](https://dlmf.nist.gov/10.49.E3).

For fixed order zero, the finite I0 integral is valid for every complex argument, and its large-argument expansion holds on each fixed closed sector strictly inside the right half-plane. These are precisely the definitions, branches and sectors used here. See [I0 integral](https://dlmf.nist.gov/10.32.E1), [fixed-order asymptotic](https://dlmf.nist.gov/10.40.E1) and [defining series](https://dlmf.nist.gov/10.25.E2). The supplied proofs also derive these specialized estimates.

The restored local_mellin source's Bessel application is conditional on an older complex-order theorem. That theorem was not imported: K5–K8 independently supply integer-order membership. The supplied new/PROOF_NEW.md and SOURCE_AUDIT.md were used to check the referenced exact N definitions; their older inverse/existence claims are outside scope. The restored spectral source's applicable all-index algebra was compared directly; no historical good-radii or endpoint verdict was substituted.

## Byte integrity and computations

All 148 selected whole files were restored and re-read at the filesystem level against every declared length and SHA-256. All 47 supplied JSON records were reconstructed and compared in full. A second recursive comparison checked both types and values of all 6,225 scalar leaves. This is recorded in restored/RESTORATION_RECEIPT.json and TYPED_JSON_READBACK.json. These checks establish data integrity, not mathematical reading or historical backend identity.

Math scripts were inspected and executed only as byte-exact physical copies of restored sources, using C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. No packages or runtimes were installed or changed.

| Execution | Fresh result and scope |
| --- | --- |
| Native owned_checks_v1 | Expected missing-mpmath failure retained, with actual stderr; no replacement runtime |
| Native v2 and v3 | Exit 0; full JSON values and bytes equal their supplied respective versions |
| Native exact_root_brackets | Exit 0; four rational brackets, full output equal |
| Root-reproduction v3 and root brackets | Both exit 0; exact outputs equal originals |
| Independent Borel exact_checks | Exit 0; 2,120 rational cases, complete JSON and bytes equal |
| Angular exact_checks | Exit 0; 200 factors and 24 boundary cases, complete JSON and bytes equal |
| Algebra exact_checks | Exit 0; 127 cases and 3,428 coefficients, complete JSON and bytes equal |
| Negative-germ exact_checks | Exit 0; 240 ratio, 99 V'', 96 parity and 39 torus checks; 1,454 JSON leaves equal |

The native Decimal diagnostics are finite, noninterval, 180-digit observations. In particular the n=220 Y diagnostic is below working precision; it is not a tail certificate. None of these finite checks proves B17.

Historical code versions, diffs, assembly failures and raw records remain byte-exact in restored/. The cross-review's first new JSON readback used a wrong default text codec; its actual failure is preserved in counterexamples/VALIDATION_FAILURE.txt and the successful UTF-8 readback in READBACK.json. This data-readback failure did not change any mathematical source or result.

## Reproduction and output map

Use the existing allowed interpreter with -X utf8 -B. The exact supplied decoder and its transport data are in transport/; restore to a new unused directory. verify_typed_transport.py performs the stricter full type/value comparison. reproduce_native.py records the native executions using exact source copies and preserves stdout/stderr. For the three independent exact_checks scripts, use a new unused directory and copy the restored script unchanged before running it, because some scripts exclusively create their JSON output. Do not overwrite the preserved executions.

statement_checks.snapshot.json and reference_checks.snapshot.json contain the complete aggregated reasoning records. abstract_closure/ and counterexamples/ contain independently scoped reports and exact reproduction artifacts; native_reproduction/ contains the native raw logs and sources. READ_COVERAGE.json distinguishes mathematical reading from byte restoration and duplicate/provenance data. CHECKSUMS.sha256 binds the stable run artifacts, excluding the live service log and itself.

The machine-readable final report is verification.json. It contains no active critical errors and one unresolved gap, M102-G1; under the requested strict rule its verdict is wrong. The physical inverse-obstacle problem remains unresolved and has not been promoted by this audit.
