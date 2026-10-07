# Independent PHYSICS review: actual one-step contraction, V3

**CHECKPOINT**

RH_MODE=RETHLAS_ONLY. Independent NONAUTHOR review. No critical physical error or remaining scoped gap found in the bound finite-step theorem and its qualified discussion. This is not a fresh-service verdict or a resolution of the original problem.

## Binding and actual review order

I read E_V2 completely and reconstructed its physical correction, complete outgoing tail and nonlinear remainder. That full review remains preserved as CONTRACTION_REVIEW_V2.md. ANALYSIS's smooth-limit observation was relayed by the root, explicitly attributed, and checked independently. I then bound and read the exact V3 delta.

Current complete input: `tasks/R1/ACTUAL_ONE_STEP_CONTRACTION_PROOF_V3.md`, SHA256 `5a2f93fb9db582d1436a48bbc685299489da6a462c7f681dc4a43919aa9d32b3`. Its fixed physical Taylor dependency is D_V2, SHA256 `39ac33a6b4ca4ae8b407d7ccf260a464db2d6711564cbf0871e5913b8a593cff`, independently reviewed in RATE_BARRIER_REVIEW.md. Exact copies, binding JSON and the V2-to-V3 patch are preserved. The only V3 changes are its version notice and the conditional iteration scope paragraph; no finite-step formula, hypothesis or exponent changed.

## Exact scoped theorem and hypotheses

At the stated fixed nested radial matched seed and for the common full auxiliary incident field I_epsilon=(1-epsilon)I0+epsilon p_d, E constructs explicit real finite-harmonic graph functions f_a,f_b. For every positive tau and sufficiently small real nonzero epsilon, their fixed C^(m,alpha) norm is at most C_tau|epsilon|^(3/4-tau), and their actual full-complex far-field residual is at most C_tau|epsilon|^(3/2-tau). The obstacles remain distinct, positive, nested, bounded, complete C-infinity radial graphs with connected exteriors. The residual ratio to the undeformed pair tends to zero, while the residual remains nonzero.

No incidence is replaced by a finite expansion. The original coefficient-one plane occurs inside an auxiliary mixture, whose small-epsilon regime does not reach the original endpoint epsilon=1.

## Independent physical reconstruction

For each retained degree, alpha_l=(2l+1)i^l-M1_(l=0) is the exact incident derivative coefficient. With C_l=exp(iA)alpha_l and t_l=-i exp(-iA)Im C_l, the phase-normalized total derivative is exactly the real radial combination Re C_l j_l+Im C_l y_l. The two graph coefficients in (2.1) are its negative values divided by exp(iA)q_a=M/a and exp(iA)q_b=M/b. Thus the controls are real deformations of both physical walls with the correct material-outward normal signs. Reference exterior uniqueness identifies these boundary solutions with the actual first variations.

The construction works in every retained low resonant degree without a singular inverse; it chooses the zero free resonance parameter. It does not delete the full shell eigenspace or impose a simple-eigenvalue hypothesis. Degrees above N retain their complete incident derivative and physical plane response.

The Legendre polynomial coefficient recurrence gives the explicit conservative norm estimate S_l<=3^l. Its ordinary derivatives add powers of l, and a fixed finite smooth sphere atlas gives a C^(m+1) bound, hence the required C^(m,alpha) bound. The Hankel upper estimate therefore yields ||h_a^N||_X+||h_b^N||_X<=C K^N(1+N)^p D_N in the same graph norm used by the nonlinear Taylor estimate. It is not a modal L² surrogate.

For l>N the physical outgoing difference coefficient is bounded by [A^(2l+1)+B^(2l+1)]/D_l². The factor (2l+1) from the plane coefficient cancels the corresponding factor in (2l+1)!!. The far-field multiplier has modulus4pi/k and the Legendre squared norm is4pi/(2l+1), so Parseval yields the complete positive tail sum. Its successive ratio is at most K0²/(2l+1)^4, giving a geometric bound C K1^N/D_N². All omitted angular degrees are included; no zero tail is presumed.

With N maximal such that D_N<=|epsilon|^(-1/4), the exact next-index ratio gives D_N>|epsilon|^(-1/4)/(2N+1). The factorial lower bound makes N=o(log(1/|epsilon|)), absorbing every fixed exponential and polynomial factor. The actual graph f=epsilon h^N then satisfies delta<=|epsilon|^(3/4-o(1)). Its C² norm tends to zero, making the stated positive-radius and gap inequalities valid. Each individual graph is finite harmonic and smooth, and no limiting nonsmooth material is used in the finite-step construction.

D_V2 supplies a uniform Taylor estimate for the actual physical response throughout this fixed graph neighborhood. Its explicit transport subtraction turns the zero-trace material derivative into the Eulerian derivative with boundary -h q, and both agree near the fixed outer sphere. Consequently the Taylor linear term is exactly the one corrected above. The complete actual residual is bounded by

    |epsilon| C K1^N/D_N² + Cdelta² + C|epsilon|delta.

These terms have exponents 3/2-o(1), 3/2-o(1), and 7/4-o(1). This proves the asserted residual bound for every tau>0. The norm estimate concerns the actual nonlinear outgoing solution; no numerical residual or formal truncated response is substituted.

The undeformed residual is exactly epsilon P, where P is nonzero because a sufficiently large-degree radial determinant is strictly positive and the corresponding full plane coefficient is nonzero. Dividing the new estimate by |epsilon|||P|| gives a ratio tending to zero. On the other hand, tau=1/24 gives delta<=C|epsilon|^(17/24), with 17/24>2/3. D_V2 applies to these same smooth actual graphs and forbids exact zero residual for small nonzero epsilon. These conclusions are mutually consistent: the construction is a strict contraction, not an exact root.

## V3 scope repair and first open arrow

V3 correctly requires an admissible C-infinity limiting pair in the hypothetical iteration argument. Convergence in C^(m,alpha) alone does not preserve C-infinity regularity. With the added qualification, the actual far-field map's chart continuity passes a zero residual limit to an admissible smooth pair, so the stated rate barrier applies. This closes the identified scope issue without changing the finite-step theorem.

First unproved physical arrow: control subsequent actual nonspherical corrections so that they preserve admissibility and converge to complete data equality outside the excluded size region, then address the original plane endpoint. The present response-specific radial correction supplies no such inverse or convergence result.

The ordinary shape derivative source is Kirsch1993, Theorem2.1 and Remarks(a),(b), DOI10.1088/0266-5611/9/1/005. Its complete staged proof was read in this review lane. The stronger analytic remainder, all-mode Hankel bounds and exact integer-degree choices are reconstructed in D_V2/E_V3 and this review, rather than imported from a first-derivative theorem. Exact independent rate algebra checks and raw output remain in rate_exact_checks.py and RATE_EXACT_OUTPUT.json. No verifier or formalization was run by this reviewer.
