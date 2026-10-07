# Independent audit of Sections 2–6 and Appendix F

Run: `20260918T002304Z_a5b57fced903`  
Role: bounded independent mathematical reviewer; `RH_MODE=AUDIT_RH`  
Allowed history: supplied statement, proof, AGENTS instructions, and the required sequential-verification skill. No earlier run or author-side verdict was used.  
Scope: mathematical reasoning in Sections 2–6 and Appendix F. External-paper attribution, copying provenance, and Sections 7–12 belong to other review lanes. This note does not promote the original global inverse-scattering target.

## Assumptions checked

(A) uses an embedded smooth hypersurface and a real-analytic function with a nonzero germ at the point. (B) additionally uses smooth sound-soft physical total fields, connected actual exteriors, the identical coefficient-one incident plane, outgoing scattered fields, equal complete far fields, and the precise full-neighborhood/exposure hypothesis. The fixed-domain appendix works with a bounded fixed smooth obstacle whose full exterior is connected, or the empty obstacle, and real reference frequency k > 0.

## Sequential findings

1. **Section 2, direction and graph.** The directions transverse to the hypersurface and those on which the first nonzero homogeneous Taylor polynomial does not vanish are both open dense sets. Their intersection supplies the required coordinates and finite y-order. No gradient assumption on f is needed.

2. **Section 2, contour polynomial.** Shrinking the x-polydisk preserves the absence of boundary zeros and the number q of interior zeros. The logarithmic-derivative integrals give their power sums with multiplicity. Newton identities give a monic holomorphic polynomial; real coefficients on real x follow from conjugation invariance. The original smooth graph is consequently a root of this polynomial. These implications are valid.

3. **Section 3, square-free reduction.** Over the field of convergent meromorphic t-germs the square-free part is monic with nonzero discriminant. After shrinking, all relevant exceptional points lie at t = 0. The distinct roots form a finite unbranched covering of the punctured disk; a finite power substitution kills its monodromy. Original monic-polynomial root bounds hold on this entire covering and justify removability at its center. There is no unproved bounded-root hypothesis.

4. **Section 3, smoothness removes fractional powers.** On a positive ray the smooth selected root follows one analytic branch, because distinct roots cannot exchange without meeting. Equality on the positive ray identifies every derivative at zero. The Taylor series of h(z^N) has only exponents divisible by N, so the holomorphic branch is a convergent power series in t. Applying the same argument on the negative side yields the same Taylor coefficients. This is valid at every interior t, including t-values used later on radial segments.

5. **Section 4, Baire step.** Every direction belongs to some E_N because its line Taylor series converges. The E_N are closed. A nonempty relatively open subset of the full cube contains a cube of positive side within its interior, so the claimed local bound on all homogeneous polynomials follows.

6. **Section 4, polynomial bound.** The product Chebyshev coefficient bound is at most 2^m times the supremum. The recurrence gives coefficient sum at most 3^l. Affine substitution multiplies this by at most max(1,(1+|v0_i|)/b)^l. There are at most (j+1)^m terms, each with each index at most j. The displayed C^(mj) bound is therefore valid, though not sharp. The resulting exponential bound gives absolute convergence on a common complex polydisk.

7. **Section 4, equality rather than merely a convergent jet.** Both g and the constructed G are analytic at every point of each real line segment in the smaller ball. They agree near its origin by their Taylor series. The one-variable identity principle extends this agreement throughout that segment. This correctly rules out a nonzero flat remainder. The proof of (A) is complete within the reviewed standard complex-analysis and Baire dependencies.

8. **Section 5.** A nonzero complex analytic germ has at least one nonzero real-component germ. The lift exp(kt)U is harmonic because its additional second derivative is k^2 exp(kt)U. Analytic continuation on the connected exterior and the coefficient-one incident field plus outgoing O(1/r) asymptotic ensure the physical total field is nontrivial as a germ at every exterior point. These are the hypotheses needed to apply (A).

9. **Section 6, exposed patches.** The identical incident plane cancels from U1-U2. Equality of complete far fields and Rellich give equality on the unbounded common exterior only. At a patch strictly in the other exterior, the other field has a full analytic neighborhood. Equality on the exposed half-neighborhood and the smooth zero trace give zero on the wall. Applying (A) does not divide by a normal derivative and remains valid at critical zeros.

10. **Section 6, strict nesting.** Compact inclusion of the inner solid makes G2 a subset of G1 and places the entire outer boundary in G1. Connectedness of G2 makes the unbounded common exterior equal to G2. The swapped exposed-wall argument proves analyticity of the entire outer boundary. No equality in a buried component or continuation through a solid was used.

11. **Appendix F, spaces and reference form.** The trace and compact embedding statements are the standard smooth bounded-domain consequences of local flattening and Fourier estimates. The reference form controls H1: a normalized sequence with vanishing gradients and outer trace converges strongly in H1 to a constant with zero outer trace. Connectedness of X follows from the obstacle-free collar, as stated. The empty obstacle case is covered.

12. **Appendix F, outgoing radial formulas.** Reindexing j = l-m in the displayed h_l series gives the displayed B_l formula exactly. Its coefficient ratio is

   `2^m l! (2l-m)! / ((l-m)! (2l)!) = product_{h=0}^{m-1} 2(l-h)/(2l-h)`.

   Every factor is in (0,1], and 1 minus the product is bounded by m(m-1)/(2l). The exponential-series tail obeys the claimed O(1/l) bound on fixed disks. Cauchy estimates preserve this bound for fixed derivatives, and the nonvanishing of exp(-iz) then gives B_l'/B_l = -i + O(1/l).

13. **Appendix F, Wronskian and DtN.** The sign and normalization are correct. Independently, the real radial ODE implies W' = -2W/z; the leading outgoing asymptotic fixes W = 1/z^2. Therefore h_l has no positive-real zero. Logarithmic differentiation gives exactly

   `T_lambda,l = -(l+1)/R + lambda(i+B_l'/B_l)`.

   The residual has entries O(1/l), and its H^(1/2)-to-H^(-1/2) tail norm is O(1/l^2). Multiplicity of spherical modes does not affect this diagonal operator-norm estimate. Finite-mode holomorphy and uniform tail estimates establish the claimed operator holomorphy and compactness.

14. **Appendix F, invertibility.** The mass term and DtN residual are compact perturbations of the coercive reference form. At real k the imaginary Green identity, together with

   `Im T_k,l = 1/(k R^2 |h_l(kR)|^2) > 0`,

   forces every outer coefficient to vanish. The outgoing extension has matching zero Cauchy data across the sphere, hence is a weak homogeneous Helmholtz solution across it; interior analyticity gives zero on the connected exterior. Fredholm index zero then gives invertibility. The signs in the total-field right-hand side are correct.

15. **Appendix F, regularity and far field.** Fixed-chart elliptic regularity applies to the homogeneous inner Dirichlet trace and gives the stated smoothness and local higher-Sobolev parameter dependence. The reciprocal h_l(lambda R) has factorial decay for fixed R near positive real k. This justifies smooth far-field coefficients; the stated alternative Green representation with smooth sphere data also directly supplies the far-field asymptotic. Zero complete far field forces every outgoing spherical coefficient to vanish, and connected-domain analytic continuation gives precisely the Rellich implication used in Section 6.

## Findings and limitations

No critical mathematical error or substantive proof gap was identified in the assigned portions. The physical connected-exterior and smooth-boundary hypotheses are used, not redundant; their inclusion in the phrase “actual original-admissible” should be retained when the scoped statement is reproduced independently. The source-copying and earlier-reading assertions are provenance claims, not established by this mathematical audit.

No first unsupported implication occurs within the assigned proof. The global contact-to-full-neighborhood implication discussed in Section 6 is explicitly withheld; this audit does not supply it or assert a global uniqueness result.

Reproduction requires reading the assigned portions and checking the contour-root construction, the Chebyshev coefficient estimates, and the displayed radial identities above. No numerical residual, unvalidated computation, or model consensus is used as mathematical evidence.
