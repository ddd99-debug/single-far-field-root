# Arithmetic audit and fresh reproduction

Terminal verdict for this bounded computational subtask: `CERTIFIED_NUMERIC`.

RH_MODE = AUDIT_RH. Allowed evidence: the current user-supplied proof packet, its current-run `prompt.md` copy, and fresh verifier-owned work. Requested mathematical model: gpt-6-astra / ultra. Effective backend: unverified.

## Statement and hypotheses

Audit the supplied `dyadic_interval.py`, `certify.py`, and `check_exported_assertions.py`; execute the supplied certificate at N = 80 with Q = 2^1024, g0 = 2710564338967/10^12, mu0 = 7894904058377/10^13, half-width 1/100000, and compare fresh exact endpoints against the supplied JSON. The code's analytical interpretation as a physical scattering certificate remains subject to the independent full-proof audit performed by the root verifier.

## Reproduction and provenance

All three Python files were transcribed from the current user message into this new directory. Comparison against explicitly named accompanying-file fences in current-run `prompt.md` confirms equality after removing only terminal blank lines. No author source was opened or changed. Extracted supplied copies have the `supplied_` prefix; the executed files and their hashes are recorded in `execution_provenance.json`.

The prescribed Python executable initially raised `ModuleNotFoundError: No module named 'numpy'`. That real failed launch is preserved in `initial_launch_missing_numpy.txt`. Its own installed base-runtime tree already contains compatible NumPy 2.3.5. A process-local PYTHONPATH exposed that existing package while retaining the prescribed interpreter. No package, runtime, library, or environment was installed, downloaded, upgraded, or replaced. Exact PYTHONPATH, NumPy module location, interpreter, versions, commands, timings, and failure/recovery details are in the provenance JSON.

The unchanged certificate exited 0 after 44.65 seconds. The unchanged exported-assertion checker also exited 0. The fresh `certificate_core_exact.json` and `certificate_tail_exact.json` have **every JSON value, including every raw integer endpoint, identical** to the supplied corresponding files. Byte equality is not claimed: native Windows newline conversion and the extracted final newline differ. `independent_arithmetic_checks.json` records this distinction.

Raw logs: `certificate_output.txt`, `check_exported_assertions_output.txt`, `initial_launch_missing_numpy.txt`. The actual certificate prints PASS only after all assertions have executed; this audit also checked their enclosure meaning independently.

## Sequential code audit

1. **`I.__init__`, addition, negation and subtraction.** Exact rational values are enclosed with floor(xQ) and ceil(yQ). Python integer `//` is floor division for both signs; the negated-floor construction is ceiling. Addition and sign reversal preserve inclusion exactly. Raw intervals are used only where integer endpoint interpretation is intentional.

2. **`I.__mul__`, reciprocal, division and powers.** Multiplication takes all four endpoint products and divides outward by Q. On an interval avoiding zero, reciprocal is decreasing on either sign component, so the endpoints are floor(Q^2/hi) and ceil(Q^2/lo), including negative intervals. The explicit zero exclusion is sufficient. Powers use inclusion-preserving repeated multiplication; possible dependency overestimation does not invalidate them. No negative powers are accepted.

3. **Square and square root.** `sq` uses zero as the lower square exactly when zero is contained; otherwise it takes the smaller endpoint square. `sqrt` floors sqrt(lo Q) and ceilings sqrt(hi Q) by exact `isqrt`, asserting nonnegative input. `absup` is a valid supremum upper bound. `midfloat`, `widthfloat`, and `repr` do not enter trusted enclosure operations.

4. **Complex rectangles.** `C` multiplication encloses the defining real and imaginary bilinear formulas. Complex inversion uses (Re z - i Im z)/(|Re z|^2+|Im z|^2); the real reciprocal assertion rejects a denominator interval containing zero. The enclosure may be wider from dependence but remains valid. `abs1up` dominates the complex modulus. `abs2` encloses its square. Floats are first converted to their exact `Fraction` values; none is treated as an analytic enclosure.

5. **`expi`.** Degree 180 Taylor summation at a dyadic real midpoint is enclosed by interval arithmetic. The exact rational remainder 3^10 10^181/181! bounds the complex Taylor remainder for |x| <= 10. Each sine/cosine component changes by at most the real interval radius; adding that radius to both components is valid. The assertion limits the argument domain. The choice of midpoint rounding is covered by the maximum radius.

6. **Hankel values and derivatives.** h0 = -i exp(ix)/x and h1 = -exp(ix)(1+i/x)/x match the outgoing convention. The three-term recurrence and hp0 = h0(i-1/x), hp_l = h_(l-1) - (l+1)h_l/x are correct. Every actual reciprocal encountered passed its nonzero interval assertion.

7. **`js`.** The leading recurrence produces 3^l/(2l+1)!!. The term recurrence is -9/[2n(2l+2n+1)]. After the retained 120 nonconstant terms, the alternating remainder is bounded by the next term for every l >= 0. The lack of initial decrease at l = 0 does not affect this far-tail bound. The full retained-degree interval calculation establishes j0(3)>1/24 and j_l(3)>0 for 0 <= l <= 80. The separate all-degree elementary lower bound in the proof is needed for the infinite tail; the code does not falsely claim its finite loop proves all degrees.

8. **Legendre recurrence and intersections.** Both value and differentiated recurrences are correct. Intersecting with |P_l| <= 1 and |P_l'| <= l(l+1)/2 preserves every true value for the asserted real mu interval. The derivative bound follows, for example, by the usual parity expansion of P_l' into lower P_j and summing its positive coefficients. No zero of a target j_l is divided out in the translation calculation.

9. **Translation entries.** The factorial table covers all indices through 4N+1; s, s-n, s-l, and s-p are nonnegative on the triangle/parity summation. `w` equals the supplied exact squared-zero-3j factorial formula. The coefficient sqrt((2n+1)(2l+1)) j_n(3)/h_l(3) i^(n-l) (-1)^(n+l) times the finite p sum agrees exactly with proof (2). Only h_p is replaced by h_p' in the derivative. The mathematical addition theorem is a separate audited dependency; no quadrature or floating evaluation enters these entries.

10. **`point` and `pdot`.** Candidate inverse entries are converted to exact dyadic singleton values and asserted to be singleton. For u+iv times [a+ib], the code forms ua-vb and ub+va with correct sign-dependent endpoint choices. All integer products are summed before one outward division by Q. The resulting residual encloses I-Rhat A(R) for every R in the box.

11. **Inverse norm proof.** The integer matrix E bounds complex entry moduli via abs1. Its row sum e/Q bounds the induced infinity norm. The Frobenius calculation uses sum(E_ij^2)/Q^2; the apparent extra `/Q` after a raw interval is the required second scale factor. The same scaling holds for sum(u^2+v^2) of Rhat. A Frobenius residual below 1 implies the finite square A is invertible and ||A^-1||2 <= ||Rhat||F/(1-||I-Rhat A||F). The code checks both strict norms, then M < 16. It does not presume the floating inverse is correct.

12. **Neumann solution enclosures.** With e < 1, the true error solves delta = Rhat(f-Ax0)+(I-Rhat A)delta. `d` bounds the first term, and the nonnegative matrix E dominates the latter. `posmatvec` ceilings nonnegative exact product sums. The retained terms are E^j d for j=0,...,23; the remainder e^24 ||d||infty/(1-e) bounds every omitted component. Adding [-z,z] to both components gives a valid rectangle even though it overestimates a complex disk. Approximate solution vectors are guesses only.

13. **Boundary system and differentiated solve.** Off-diagonal source direction/parity is implemented exactly as stated. Incident coefficients are -sqrt(2l+1)i^l j_l(3) on the first sphere and the same multiplied by exp(iR) on the second. The latter derivative is -i exp(iR) times the positive coefficient. D_l = i/(9 j_l h_l) has the correct sign for beta = -alpha j_l and W(j_l,h_l)=i/9. `beta` and `betac` are enclosed separately; using the wider validated residual bound also for the center remains safe. Differentiating A beta=f gives the implemented rhs f'-A' beta, then the same validated solve encloses beta'. Correlations discarded in this expression only enlarge it.

14. **Finite q and Jacobian.** D_l and basis normalization are independent of R and mu. Thus the implemented q_R uses beta', and q_mu uses P_l', with no missing coefficient derivative. Both span the full stated parameter rectangle. The center q uses its own point-parameter intervals. The C0 inverse from NumPy is only a point preconditioner, converted through exact dyadic `Fraction`; its determinant is explicitly enclosed away from zero. The code encloses every entry of I-C0 DF_N and checks c<1.

15. **Exact rational infinite sums and scalar bounds.** `exact_tail_sums` implements the Newton finite-difference expansion and the identity sum_{j>=0} binom(j,k)t^j=t^k/(1-t)^(k+1), beginning at l=N+1. It is an exact rational infinite sum, not a finite cutoff. Its p=1 and p=3 instances have been independently checked against closed geometric-moment formulas. The modulus-square finite sum, auxiliary HS finite degrees 0 through 40 plus infinite tail, gamma, rho, input/output bounds, perturbation denominator, plane-wave tail ratio, beta error, retained evaluation kappa (including the corrected l=0 contribution 64), and high normal-derivative tail implement the supplied analytic estimates exactly. The code asserts all geometry/positivity and denominator conditions used here; 0<rho<1 and 0<3/s<1 follow from the asserted exact geometry. Tail interpretation as a physical pointwise error is reserved for the root's full analytical audit.

16. **Brouwer margins.** The code uses the uniform physical error bound 1/10^7 once per real/imaginary component and weights it with the absolute row sum of C0. The finite center residual plus c*eps plus this error gives both implemented deviations. The exact rational parameter rectangle lies inside its outer dyadic boxes. Using exact Rmin in tail estimates is appropriate for that exact rectangle; the finite interval calculations also enclose it. Strict comparison against the lower dyadic enclosure of eps is conservative.

17. **Output and exported assertions.** JSON records decimal strings of raw integer endpoints and denominator 2^1024. Displayed floats are not premises. The exported checker reads those raw endpoints as exact `Fraction` values and makes the intended strict comparisons. It is a consistency checker, not an independent recalculation of matrix entries; the actual fresh `certify.py` run and code audit supply the latter evidence.

## Independent computational counterchecks

`independent_arithmetic_checks.py` compared 300 deterministic signed rational real-interval cases against exact endpoint formulas; checked complex `pdot` at every rectangle corner in 20 cases; compared all 81 regular Bessel intervals with an independently summed rational series through degree 160 and its rigorous tail; checked 24 geometric-tail cases against independent moment formulas; and enclosed six real exponential endpoints using independently summed rational degree-260 Taylor series and explicit remainders. All checks passed. These finite checks supplement the preceding all-input reasoning; they do not replace it.

## Findings and scope

No critical error or missing arithmetic-enclosure justification was found in the three supplied scripts. Fresh generated endpoints agree exactly with the supplied evidence, and all asserted margins passed. The initial missing-import event was an environment issue that was resolved using an already installed compatible package; it is not evidence against the theorem.

This subtask does not certify the second-wall diagnostic ratio, construct any second obstacle, prove equal far fields, or settle the original uniqueness problem. It does not independently complete the root's proof-level review of the infinite operator, outgoing reconstruction, smooth-wall theorem, or all-degree translation theorem.

First open arrow **within this bounded arithmetic report**: the validated finite arithmetic and scalar bound formulas imply the genuine infinite-system physical q estimate. That analytical implication belongs to the root's independent audit and is not asserted from a printed PASS or from this subtask verdict.

## Reproduction instructions

In a fresh directory, take the three supplied Python files. Use the existing interpreter `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`. If its default module path has no NumPy, set only the invoking process's PYTHONPATH to the already installed compatible directory `C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/Lib/site-packages`. Run `python -u certify.py` and then `python -u check_exported_assertions.py`. This execution writes JSON beside the scripts. `run_reproduction.py` is the verifier launcher used here and preserves combined stdout/stderr plus execution metadata. No installation step is part of reproduction.
