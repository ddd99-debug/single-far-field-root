# Detailed sequential verification

RH_MODE = AUDIT_RH. This archive contains the recorded deductions for the submitted proof and its complete carrying dependencies.

The root's main-proof checks follow its textual order. Each dependency audit follows the order of its assigned supplied arguments. Overlapping checks are retained, and the root's final reconciliation discharges the initially pending dependencies.

## statement_checks

### 1. Statement hypotheses and audit scope

Role: root. Status: checked.

- Fixed real k=1, d=e_z; a,b first two positive j_1 roots at stated intervals; xi=a/b in (0,1), beta=b^2/a, kappa_R nonzero.
- Actual bounded S solving full displayed HS=q; Y_j=S_j-S_{j+2}; complete accompanying first-order existence/certificate to be independently checked.
- Exact tail asymptotic Y_l=C(-i)^l beta^l/(2l-3)!!(1+O(1/l)), C=xi/(2b^2(1-xi^2))>0; complete accompanying derivation to be checked.
- Sufficiently large L with finite arbitrary comparison conventions as specifically defined; no numerical threshold claimed.
- All six assertions scoped to linear decomposition, exact quadratic identities, output transfer and Borel remainder; no actual N lower-growth or original conjecture conclusion.

Critical errors: []

Gaps: []

### 2. Main proof §1, equations (1)–(3)

Role: root. Status: checked_with_carrying_dependencies_pending.

- Compared S,H,q,Y notation with the complete supplied first-order construction: d_j equals d_j^*, r_j equals R_j, all j>=2 and missing low S terms agree.
- The actual alpha_a=Y and alpha_b=tau Y identify the same m=2 coefficients; B is the real angular identity (1-t^2)P_l'' into P_j.
- From W_0|R=(1-t^2)K_R#, the outgoing DtN plus the plane residual gives P_R=diag(lambda_R) B conjugate(alpha_R)+G_R; j_l h_l'-j_l' h_l=i/R^2 gives g=-i(2l+1)i^l/(R^2h_l).
- Bounded existence/invertibility and asymptotic (1) are explicit carrying dependencies, sent for independent audit and certificate replay.

Critical errors: []

Gaps: []

### 3. Main proof §2, equation (4): factorial sequence operations

Role: root. Status: checked.

- Finite changes/conjugation preserve A_s; shifts change factorial ratios by fixed polynomials absorbed into geometric constants.
- For l,m>=0, l!/(l+m)! <=1/m!; the absolutely summable A_s tail bound proves full and parity tail closure.
- B adds a polynomial diagonal multiplier to a polynomial times a parity tail, hence preserves A_s.
- Geometric lower-bound division changes only A; coefficientwise A_s times A_t is A_{s+t}. No assertion about angular products is used.

Critical errors: []

Gaps: []

### 4. Main proof §2, equation (5) and exponential-type converse

Role: root. Status: checked.

- Legendre recurrence bounds absolute coefficient sums by 3^l; fixed derivatives add polynomial l factors. Absolute local uniform convergence and (sl)!/(l!)^s<=s^{sl} give the stated order 1/s upper bound.
- Cauchy at radius n/B and Stirling with polynomial factors absorbed into B_1 give Taylor coefficients in A_1.
- Weighted derivative-Legendre orthogonality removes Taylor degrees <=l-2. The squared norm 2l(l+1)/(2l+1) and weighted Cauchy–Schwarz bound the remaining projection by a polynomial factor times the Taylor tail, yielding q_l in A_1.
- Finite products of exponential-type entire functions remain exponential type; polynomial factors are absorbed into exponential constants.

Critical errors: []

Gaps: []

### 5. Main proof §3, equations (6)–(9): real comparison and denominators

Role: root. Status: checked.

- The all-order j and h bounds imply sup_{0<R<=b}|j_l/h_l|→0. Consequently y_l cannot vanish on this interval at sufficiently large l and retains its negative small-R sign.
- The upper/lower h bounds and |y|^2=|h|^2-j^2 give y_l(R)=-D_l R^{-l-1}(1+O(1/l)).
- Taking fixed-radius ratios gives nu_l=xi^{l+1}(1+O(1/l)); subtracting indices j and j-2 yields e_j^0=xi^{j-1}(xi^2-1)(1+O(1/j)); the analogous h ratio gives the same formula for e_j.
- Since 0<xi<1 is fixed, both absolute lower bounds hold for every sufficiently large L. Low-index real choices and zero S^0 definitions cause only finite changes.
- j_l,1/h_l,1/y_l at fixed radii lie in A_1, using D_l>=(l!) and eventual |y|>=|h|/2.

Critical errors: []

Gaps: []

### 6. Main proof §3, equations (10)–(11): exact transfer differences

Role: root. Status: checked.

- tau-nu=(j_b-nu j_a)/h_a follows by canceling imaginary y components exactly.
- The real numerator is in A_1 and 1/h_a is A_1; hence rho is A_2.
- Re(tau)-nu=(j_b-nu j_a)j_a/|h_a|^2 is A_4, not merely A_2.
- delta=rho-conjugate(rho) is A_2; e-e^0=rho_j-conjugate(rho_{j-2}) is A_2. Finite initial values preserve these classes.

Critical errors: []

Gaps: []

### 7. Main proof §4, Theorem 4.1, equations (12)–(14)

Role: root. Status: checked.

- r lies in A_1 since j lies in A_1 and tau is geometrically bounded; divide by the eventual geometric e lower bound to obtain q in A_1.
- Each of the three nonzero entries of H-I, regarded as a sequence of row index, lies in A_2; bounded S gives S-q in A_2 and hence S in A_1.
- Reusing the exact same infinite row identity now multiplies A_2 entries by fixed shifts of S in A_1, obtaining S-q in A_3.
- r-r^0= -(-i)^j conjugate(rho_j)j_j(a)/2 lies in A_3; (1/e)-(1/e^0)=(e^0-e)/(ee^0) lies in A_2. Thus q-S^0 lies in A_3.
- Fixed shift differences give Y-Y^0 in A_3 and Y,Y^0 in A_1. alpha_b-alpha_b^0=tau(Y-Y^0)+rho Y^0 lies in A_3.
- Applying the already checked entire-series estimate gives the order-1/3 E_R bound. The use of bounded S awaits only the carrying dependency replay/audit, not a truncated solution.

Critical errors: []

Gaps: []

### 8. Main proof §4, equation (15): standing parity

Role: root. Status: checked.

- Every S_j^0 and Y_j^0 is (-i)^j times a real number, including the finitely altered cutoff indices because shifting by 2 changes phase by -1.
- nu_l is real; conjugating alpha_l^0 multiplies it by (-1)^l, which matches P_l''(-t)=(-1)^l P_l''(t).
- Subtracting K=K^0+E gives K#(t)-K(-t)=E#(t)-E(-t); the growth bound is preserved. This gives no individual bound on K(-iT).

Critical errors: []

Gaps: []

### 9. Main proof §5, equations (16)–(19): linear radial transforms

Role: root. Status: checked.

- h_l'=h_{l-1}-(l+1)h_l/R and the fixed-radius bounds give lambda_l=-(l+1)/R+O(1/l). The same eventually nonvanishing y recurrence gives mu_l=-(l+1)/R+O(1/l); finite initial values are harmless.
- The Wronskian gives lambda-mu=-1/(R^2 y h) and Im(lambda)=1/(R^2|h|^2), both A_2.
- Direct subtraction gives g-g^0=(2l+1)i^l j/(R^2 y h), in A_3.
- Using B's A_s preservation, every displayed linear difference is a polynomially bounded multiplier times an A_3 difference or an A_2 multiplier times an A_1 coefficient.
- J^(2)K and J^(0)((1-t^2)K#) each have A_3 coefficients by coefficientwise multiplication after the appropriate basis identification. No bound is inferred for a product with another field.
- The optional real-part identity C-mu=-j/(R^2 y |h|^2) lies in A_4.

Critical errors: []

Gaps: []

### 10. Main proof §6, equations (20)–(22): radiation remainder and nonpolynomiality

Role: root. Status: checked_with_Y_dependency_pending.

- Exact cancellation of the comparison coefficients gives R_rad=sum rho_l Y_l P_l''=E_b-V_2E_a; rho in A_2 and Y in A_1 give A_3.
- The Bessel leading term and negative y asymptotic give rho_l=i a(ab)^l/(D_l E_l)(1+O(1/l)); the subtracted nu j_a term has relative size O(xi^(2l+1)).
- Multiplication with the proved Y asymptotic yields the stated i a C(-i)^l b^(3l)/(D_{l-1}D_lD_{l+1})(1+O(1/l)), so all sufficiently large coefficients are nonzero.
- If the entire function were polynomial, multiplying it by Psi^2=(1-t^2)e^(2i phi) would be a finite spherical polynomial. Orthogonality of its smooth m=2 harmonic series would force the high alpha coefficients to vanish, a contradiction.

Critical errors: []

Gaps: []

### 11. Main proof §6, equations (21)–(23): exact logarithmic ray growth

Role: root. Status: checked.

- The finite Legendre coefficient formula makes every term of i^(2-l)P_l''(iT) positive and bounds the p-th term ratio by l/(2pT^2), yielding 1<=E_l(T)<=exp(l/(2T^2)) for all l>=2,T>=1.
- The phases i(-i)^l i^(l-2) are all -i. Using c_l/D_l=1/l! and D_l=2^l l! exp(O(log(l+1))), the ideal positive summands equal x^l/(l!)^3 times positive polynomially bounded factors, with x=b^3T/4 and a common T^-2.
- The l=floor(x^(1/3)) term gives log lower bound 3x^(1/3)-O(log(x+1)). Polynomial-factor upper bounds by C_epsilon exp(epsilon l) and the A_3 sum inequality give limiting upper constant 3.
- The all-index E_l bound changes x to x exp(1/(2T^2)), leaving the normalized limit unchanged.
- After any fixed finite cutoff, the complex O(1/l) coefficient errors have arbitrarily small uniform relative magnitude versus the positive sum; the finite initial polynomial is negligible. Thus cancellation cannot change the limit 3b/4^(1/3).
- This conclusion concerns R_rad only; it does not imply a lower bound for N.

Critical errors: []

Gaps: []

### 12. Main proof §7, equation (24): actual central load and all cross terms

Role: root. Status: checked.

- The m=1 quotient of f_R partial_r W_p is -(K_R P_R+(1-t^2)K_R#L_R)/kappa_R; taking its imaginary part and entire extension yields exactly the displayed Q_R.
- Expanding each of the four quadratic expressions after K=K^0+E,L=L^0+F,P=P^0+H yields the displayed twelve terms, with the minus signs and conjugations preserved.
- The factors E,F,H have A_3 spectral coefficients, but no A_3 class assertion is made for products such as E P^0, K^0 H or E#L^0. The proof correctly retains those terms.

Critical errors: []

Gaps: []

### 13. Main proof §7: parity of q_R^0

Role: root. Status: checked.

- Real mu preserves phase parity of the P_l'' coefficients of L_R^0. The operator B only couples equal-parity indices, and g_l^0 is i^l times a real factor, so the P_l coefficients of P_R^0 also satisfy conjugate(c_l)=(-1)^l c_l.
- Thus K^0#,L^0#,P^0# equal their values at -t. Substitution into the exact Q expression, with even factor 1-t^2, changes the sign; q_R^0 is odd.

Critical errors: []

Gaps: []

### 14. Main proof §8, equations (25)–(27): output transfer error

Role: root. Status: checked.

- Every actual K,L,P,G has A_1 coefficients and is of exponential type; finite products and the polynomial 1-t^2 preserve exponential type. The weighted projection argument of §2 gives q_R,l in A_1.
- The multiplier Re(tau_l)-nu_l is A_4 from the exact radial identity, so its coefficientwise product with the completed q_a,l is A_5.
- Applying the P_l' growth bound gives order at most 1/5 for N-N_nu. Because M^(1/5)<=sqrt(M) for M>=1, adding/subtracting this difference preserves existence of a global order-1/2 upper bound in both directions.
- Equation (27) follows by linear output transfer and splitting q=q^0+(q-q^0); projection removes the l=1 channel P_1'=1. It is not an input-wise transfer.
- The standing difference remains odd; the radiation products can generate the actual even part, which has no claimed small-growth bound.

Critical errors: []

Gaps: []

### 15. Main proof §9, equations (28)–(29): ordinary Borel representation

Role: root. Status: checked.

- The absolute polynomial coefficient bound l^2 3^l for P_l'' and the A_3 tail bound imply |e_n|<=C A^n/(n!)^3 (terms actually start at l>=n+2, so the coarser l>=n bound is valid).
- Consequently n! e_n lies in A_2. The Laurent series for B_E converges absolutely locally uniformly on C minus {0}, with bound C/|zeta| exp(C'/sqrt(|zeta|)).
- For any fixed r>0 and fixed t, uniform absolute convergence permits integration term by term on the positively oriented circle; the coefficient of zeta^-1 is e_n t^n, giving E(t).
- If the isolated singularity at 0 were removable or a pole, only finitely many negative Laurent coefficients n!e_n could be nonzero; E would be polynomial. The established nonpolynomiality of R_rad makes its Borel singularity essential.
- This representation proves neither a standing-function endpoint germ nor noncancellation of the actual quadratic N.

Critical errors: []

Gaps: []

### 16. Main proof §10: exact conclusion and unresolved endpoint

Role: root. Status: checked.

- The claimed completion is the auxiliary six-point theorem only. The remaining two-radius quadratic object is equation (27), containing all equation (24) products and its output multiplier.
- No finite probe, slow reflected-factor hypothesis, positive homogeneous-model sign or prior verdict is used to prove the six assertions.
- The original fixed-plane inverse-obstacle question, actual second-order nonrange and nonlinear continuation remain outside the proved conclusions.

Critical errors: []

Gaps: []

### 17. Main proof Section 5, equations (17)–(19)

Role: quadratic_dependencies. Status: checked.

- From j y'−j' y=R^−2, λ−μ=(j'y−jy')/(yh)=−1/(R²yh); the sign is correct.
- The difference −i/h+1/y=j/(yh), giving equation (18) including i^l and its positive sign.
- Real part C−μ=−j/(R² y |h|²); J=1/(R²|h|²). Multiplier and parity-tail operations yield A3 for the linear differences and individually J-smoothed factors; no function-product A3 assertion is used.

Critical errors: []

Gaps: []

### 18. Main proof Section 6, equations (20)–(22)

Role: quadratic_dependencies. Status: checked.

- K_b−V2 K_a has coefficient (τ_l−ν_l)Y_l; α_b^0=ν α_a^0 gives E_b−V2 E_a exactly, including finite low indices.
- Using 1/h_l(a)≈i a^(l+1)/(2l−1)!! and j_l(b)≈b^l/(2l+1)!! gives ρ_l≈i a(ab)^l/[(2l−1)!!(2l+1)!!]. The ν_l j_l(a) correction is relatively O(ξ^(2l+1)).
- Multiplication by the supplied actual Y asymptotic yields b^(3l), phase i(−i)^l and the three displayed double-factorials.
- Infinitely many nonzero coefficients imply a nonpolynomial function, since (1−t²)e^(2iφ) times the series is the orthogonal m=2 spherical-harmonic expansion.

Critical errors: []

Gaps: []

### 19. Main proof Section 6, equations (21)–(23)

Role: quadratic_dependencies. Status: checked.

- At iT, i(−i)^l times i^(l−2) is −i independently of l; the leading series is thus positive after one fixed rotation.
- c_l/(2l−1)!!=1/l! and the remaining double-factorials make the coefficient a positive polynomially bounded multiple of 4^−l/(l!)³.
- With x=b³T/4, the term l=floor(x^(1/3)) gives logarithm at least 3x^(1/3)−O(log x). Common T^−2 is logarithmically negligible.
- Polynomial prefactors are bounded above by Cε e^(εl), giving limsup at most 3 e^(ε/3)(b³/4)^(1/3); ε↓0 gives the stated constant.
- All-index E_l(T)≤exp(l/(2T²)) changes x by a factor exp(1/(2T²)), preserving the normalized logarithmic limit.
- Discarding finitely many coefficients allows the complex O(1/l) errors to be bounded by any fixed small relative constant against the positive tail. The removed polynomial is exponentially negligible, so cancellation cannot invalidate the lower bound.

Critical errors: []

Gaps: []

### 20. Main proof Section 7, equation (24) and comparison parity

Role: quadratic_dependencies. Status: checked.

- Expanding each of the four bilinear expressions in Q produces exactly three new terms, for a total of twelve, with the stated conjugations and signs.
- The coefficient property bar(α_l^0)=(−1)^l α_l^0 holds in both radii and across every finite cutoff convention. B preserves parity of indices and has real coefficients.
- Real μ and the i^l phase of g^0 imply (P^0)#(t)=P^0(−t), as well as the stated K^0 and L^0 identities.
- Replacing t by −t interchanges starred and unstarred factors in the numerator of Q and reverses its sign; q_R^0 is odd.
- Products of A3 remainders with A1 standing factors remain in the exact identity and are not assigned an unjustified A3 growth bound.

Critical errors: []

Gaps: []

### 21. Main proof Section 8, equations (25)–(27)

Role: quadratic_dependencies. Status: checked.

- Each linear factor is exponential type; finite products with 1−t² remain exponential type. Weighted projection against P_l' of Taylor approximation tails therefore gives q_R,l∈A1.
- The pointwise coefficient multiplication (Re τ_l−ν_l)q_a,l combines A4 with A1, yielding A5 in the OUTPUT basis.
- The A5 global estimate is absorbed by an order-one-half upper bound, so N has the stated order-one-half bound iff Nν does.
- Equation (27) holds with the l=1 P1' component removed as expressly stated. That removed component is a constant in t; the prose 'degree-one polynomial' refers to the l=1 spectral component and does not affect the identity or growth conclusion.
- The transfer is not moved onto separate product inputs; the comparison part stays odd and the radiation cross terms remain.

Critical errors: []

Gaps: []

### 22. Main proof Section 9, equations (28)–(29)

Role: quadratic_dependencies. Status: checked.

- The coefficient of t^n in P_l'' vanishes for l<n+2 and is bounded by l²3^l; summing the weaker tail l≥n with exponential constants preserves A3.
- Multiplication by n! reduces the factorial denominator to (n!)², so the Laurent series is locally uniformly convergent for ζ≠0 and bounded by C|ζ|^−1 exp(C'/sqrt(|ζ|)).
- Uniform absolute convergence on every circle |ζ|=r permits multiplication by exp(ζt), termwise integration and extraction of e_n t^n.
- Nonpolynomial R_rad has infinitely many nonzero Taylor coefficients; its Laurent series at zero therefore has infinitely many negative powers and an essential singularity. No property of N or a standing endpoint germ follows from this alone.

Critical errors: []

Gaps: []

### 23. Appended proof.md Section 1: Taylor equation

Role: quadratic_dependencies. Status: checked.

- The ε² Taylor coefficient is Z+f∂r W+κΨg+(1/2)j1''(R)Ψf², and j1''(R)=−2κ/R gives h=g−f²/R.
- Fixed-angle radial graphs have no angular Taylor term.
- Changing W_p to W_p−U0 subtracts κΨf from Q; f is real, so it alters only real displacement, not imaginary phase.
- Azimuthal multiplication sends W sectors 0,2 with f sectors −1,1 into Q sectors −1,1,3; smooth divisibility is separately retained.

Critical errors: []

Gaps: []

### 24. Appended proof.md Section 2: associated-Legendre identity

Role: quadratic_dependencies. Status: checked.

- Differentiated Legendre equation gives (1−t²)P_n'''=4tP_n''−(n−1)(n+2)P_n'.
- Differentiating tP_n'=nP_n+P'_(n−1) gives tP_n''=(n−1)P_n'+P''_(n−1).
- Substitution gives coefficient −(n−1)(n−2); multiplying by −sqrt(1−t²) gives the correct Condon–Shortley signs.
- The j=0 derivative vanishes. This is an all-degree argument, not an inference from the finite checks.

Critical errors: []

Gaps: []

### 25. Appended proof.md Section 3: shell resonance classification

Role: quadratic_dependencies. Status: checked.

- The positive ground state −rj1 on the interval of consecutive roots gives the H0^1 nonnegative quadratic form by density.
- For l≥2 adding [l(l+1)−2]/r² is strictly positive and excludes a kernel.
- The l=1 radial zero-left-endpoint solution space has dimension at most one by ODE uniqueness.
- For l=0, a resonance would require b−a∈πZ; the root intervals leave only π, which contradicts tan(a+π)=tan a=a≠b.
- Consecutiveness and simplicity of the chosen roots are used, not silently omitted.

Critical errors: []

Gaps: []

### 26. Appended proof.md Section 4: Green/Fredholm reduction

Role: quadratic_dependencies. Status: checked.

- Inner normal −∂r and physical areas R²dΩ give exactly b²κ_b∫θ s_b−a²κ_a∫θ s_a=0.
- The bounded-annulus self-adjoint Dirichlet problem supplies sufficiency on the orthogonal complement; this does not imply outgoing solvability.
- The real moment image (Axx+iAxy,Axy+iAyy) has exactly the constraint Im vx−Re vy=0.
- The Gram matrix for x²,xy,y² is positive definite; hence one boundary's real h can remove all three permitted real components.
- Im∫bar Ψ[b²κ_b Q_b−a²κ_a Q_a] is the sole remaining scalar and follows from unweighted conserved current when Q=f∂r W and W_R=−κΨf.

Critical errors: []

Gaps: []

### 27. Appended proof.md Section 5: central outgoing equations

Role: quadratic_dependencies. Status: checked.

- The T_l=+sqrt(1−t²)P_l' norm is 4πl(l+1)/(2l+1).
- Writing c_l=C_l−i q_a,l gives Im(τ_l c_l)=σ_l C_l−Re τ_l q_a,l; solving yields equation (5.4) with its displayed sign.
- σ_l=0 is equivalent to a real annular radial Dirichlet kernel, excluded for l≥2.
- At roots, −κ_R y1(R)=R^−2 implies τ1=a²κ_a/(b²κ_b); this identifies the resonant condition with the Green scalar.

Critical errors: []

Gaps: []

### 28. Appended proof.md Section 6: isolated smooth outgoing range

Role: quadratic_dependencies. Status: checked.

- Smooth spherical harmonic data have rapidly decreasing coefficients, and the unnormalized T_l norms change this only polynomially.
- Necessity follows by solving the exact scalar equations.
- For sufficiency, rapid C_l and q_a,l give smooth inner trace. Hankel ratios and each fixed radial derivative are polynomially bounded in l on compact [a,L] intervals, by the supplied all-order bounds and recurrence.
- Legendre derivative bounds on [−1,1] make the quotient by Ψ smoothly extend at both poles. The phase equations make that quotient real; multiplying by −1/κ_R reconstructs h_R.
- Sufficiency is only for this isolated, smoothly divisible axisymmetric h block; no conclusion about the m=−1/3 block is added.

Critical errors: []

Gaps: []

### 29. Appended proof.md Section 7: actual forcing and weighted current

Role: quadratic_dependencies. Status: checked.

- The boundary trace and real f identity imply the three amplitudes in (7.2), with the minus signs and powers s,s,s³ as written.
- Projecting with bar Ψ P_l' and using bar W=−κ bar Ψ f yields q_R,l=−F_l/(κ_R N_l).
- Applying divergence theorem to P_l'(t)J yields b²F_l(b)−a²F_l(a)=∫[P_l''(t)/r](d−t e_r)·J.
- Only l=1 has constant weight; the higher weighted currents are not forced zero by current conservation. The interpolation correction is again phase-real.

Critical errors: []

Gaps: []

### 30. Appended proof.md Sections 8–9: growth necessity and hostile forcing

Role: quadratic_dependencies. Status: checked.

- Entire quotient functions give supergeometric derivative-Legendre coefficients by weighted projection of Taylor tails; geometrically bounded τ preserves that.
- If smooth outgoing range holds, n_l=σ_l C_l and rapid C_l plus the double-factorial denominator bound yield the order-one-half growth estimate.
- The displayed finite positive Hankel-square identity and term-ratio bound imply both all-order Hankel inequalities.
- The two terms bounding σ_l give the displayed factor a(ab)^l/(D_l E_l) times [1+ξ^(2l+1)exp(b²/(l+1))].
- The explicit forcing q_a,l=0, q_b,l=1/l! for l≥2 has no l=1 component and satisfies shell compatibility but forces |C_l|≥(l+1)!/[C(ab)^l], hence fails outgoing smoothness.
- This forcing is explicitly different from the actual plane-generated forcing and cannot prove its nonrange.

Critical errors: []

Gaps: []

### 31. Appended proof.md Sections 10–12: auxiliary family and scope

Role: quadratic_dependencies. Status: checked.

- C(δ)=(e^(2iδ)−1)/2 gives j1+C h1=e^(iδ)(cosδ j1−sinδ y1) exactly.
- Simple-root implicit differentiation gives R'(0)=y1(R)/κ_R; C'(0)=i gives the real normalized inner homogeneous direction.
- Taking δ=O(ε²) realizes only the auxiliary second-order homogeneous freedom, with Herglotz incidence fixed.
- Large finite coefficients and exploratory complex-ray results are explicitly excluded as carrying proof. The unresolved actual noncancellation is not asserted.

Critical errors: []

Gaps: []

### 32. HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md Sections 1–2

Role: quadratic_dependencies. Status: checked.

- Wronskian gives α_l'=1/(r²|h_l|²)>0. Each positive Hankel-square coefficient increases with l, so l≥2 phase increments are strictly between 0 and the l=1 increment π.
- The exact h1 phase and tan-root identities give increment π; h0 increment b−a∈(π,3π/2) has negative sine.
- The m=0/2 injectivity premise is explicitly the full rapidly decreasing commutator kernel, reduced by parity-tail row subtraction to bounded HS=0.
- This conditional dependence must be discharged by the independent full H inverse audit; no old verdict is used.

Critical errors: []

Gaps: []

### 33. HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md Section 3

Role: quadratic_dependencies. Status: checked.

- Real h pairs W azimuthal orders m and 2−m; rotational projections preserve smoothness and the real divisibility property.
- For the 0,2 pair the inner relation X=bar(BY) and outer relation yield exactly the stated commutator.
- After removing this zero pair, the integrated imaginary pairing of inner and outer traces is Σ Im τ_l |c_lm|², absolutely convergent.
- There is no l=0 term; strict positive Im τ_l kills l≥2. The l=1,m=−1 term has no possible m=3 phase partner and vanishes.
- The survivor is a real multiple of Ψ at the inner sphere, equivalently a real multiple of i h1(r)Ψ.

Critical errors: []

Gaps: []

### 34. HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md Sections 4–5

Role: quadratic_dependencies. Status: checked.

- Adding t i h1 Ψ changes velocity by the real constant t y1/κ.
- The terms linear in t have azimuthal orders 0,2; the quadratic term lies only in (l,m)=(1,1). Thus every nonresonant q_R,l is invariant.
- The resonant imaginary increment is t²y1(R) and satisfies the exact τ1 relation.
- Interpolation by −U0 does not create an imaginary central high-degree contribution. No obstruction is inferred merely from kernel rigidity.

Critical errors: []

Gaps: []

### 35. exact_angular_checks.py replay

Role: quadratic_dependencies. Status: checked.

- The supplied executable code was extracted as code only, with original UTF-8 bytes and line endings retained, without utility-based logical proof splitting.
- Using the authorized installed Python, all Fraction-based P_n^3 transcription identities for n=3,…,64, norms for n=1,…,64, and Gram principal minors 3,3,8 passed with exit code 0.
- Raw source, complete stdout/stderr, generated JSON and prompt/source hash bindings are stored under dependency_quadratic.
- This is finite exact transcription support only, not a substitute for any all-degree proof or the infinite H inverse.

Critical errors: []

Gaps: []

### 36. FULL_FIRST_ORDER_KERNEL.md Sections 1–2

Role: quadratic_dependencies. Status: checked.

- The positive-ground-state argument excludes a second zero of rD_l(a,r) for l≥2; zero extension to (a,b) belongs to H0^1 and would contradict the positive quadratic form.
- D_l starts with derivative 1/a²>0, so D_l(a,b)>0 and Im τ_l>0.
- For each real-phase azimuthal pair p≥2 the imaginary Parseval identity has no l=0 term and eliminates all l≥2 coefficients; the possible p=2,l=1,m=−1 coefficient is eliminated by its missing partner.
- The p=0 singleton retains only a real l=1,m=1 coefficient.

Critical errors: []

Gaps: []

### 37. FULL_FIRST_ORDER_KERNEL.md Sections 3–4

Role: quadratic_dependencies. Status: checked.

- Smooth m=0/2 coefficients give bounded parity tails; the full commutator injectivity is the same supplied H inverse dependency, not finite matrix nonsingularity.
- Once that dependency is accepted, p=1 vanishes and the complete real kernel is c h1(r)/h1(a) Ψ.
- The additive particular solution has modes 0,2 and the interpolation adds only l=m=1. Kernel cross terms affect central degree one only; high-degree imaginary central data are invariant.
- This is conditional mathematical verification of the reduction, pending the independently reconstructed H proof in the companion lane.

Critical errors: []

Gaps: []

### 38. HIGHER_ORDER_ASYMPTOTIC_NOTE.md

Role: quadratic_dependencies. Status: checked.

- The leading r_(j−2)/e_j phase is (−i)^j, since both (−i)^(j−2)/(−i)^j and ξ²−1 are negative.
- The constant reduces to ξ/[2b²(1−ξ²)] after collecting b^(j−2)ξ^(1−j).
- The tail-row error divided by q_j has one residual double-factorial denominator times a fixed exponential and polynomial, so it is negligible relative to 1/j.
- The shifted leading quotient is O(j^−2), so Y_j=S_j−S_(j+2) has the same leading term.
- The derivative residual G has coefficient (2l+1)i^l(j_l'−λ_l j_l)=−i(2l+1)i^l/(R²h_l); the exact central load agrees with the main Q formula.

Critical errors: []

Gaps: []

### 39. ACTUAL_PRODUCT_REDUCTION.md Section 1

Role: quadratic_dependencies. Status: checked.

- Expand P=C0(s²K#)+iJ0(s²K#)+G and L=C2K+iJ2K in the exact Q expression.
- The C terms combine to K D K#−K# D K after the symmetric pieces cancel.
- Each of the four J contributions has the same negative sign after division by 2κ because conjugation reverses i.
- The triangular B identity removes the degree-m diagonal term from D(P_m''); the remaining formula has only j≤m−2 with the stated factor 2(2j+1)(C_j−C_m).

Critical errors: []

Gaps: []

### 40. ACTUAL_PRODUCT_REDUCTION.md Sections 2–4, as corrected by the supplied supplement

Role: quadratic_dependencies. Status: checked.

- τ_l≈ξ^(l+1) transports A=C,z=β to A=Cξ,z=b.
- The K leading positive sum is exactly −A T^−2(2x³+3x²)e^x.
- The original phrase treating 2(C_(l−2)−C_l)/(2l−1) as the ratio to the full P_l'' omits the E_(l−2)^0/E_l^2 factor. The submitted UNIFORM_SUMMATION_SUPPLEMENT explicitly corrects this and provides all-index estimates, so it is not an unresolved gap in the composite submitted proof.
- The factorization of q^C at K(iT)≠0 is exact; it supplies no lower bound on its bracket.
- Output transfer, numerical diagnostics and the leading homogeneous model are expressly excluded as proofs of N noncancellation.

Critical errors: []

Gaps: []

### 41. UNIFORM_SUMMATION_SUPPLEMENT.md Sections 1–3

Role: quadratic_dependencies. Status: checked.

- The stated hypotheses are sufficient with fixed R,A,z and complex η_l=O(1/l). No uniformity in varying radii is claimed.
- Exact ratios of consecutive lower Legendre terms and derivative terms are correct and bounded by n/(2pT²) or l/(2pT²), yielding E bounds for every index.
- The c_j/c_m product and logarithmic bound establish the stated universal geometric/square-root estimate.
- The K sum is evaluated by exponential factorial moments; replacing x by u=x exp(1/(2T²)) gives relative O(1/T), and the η error loses one power of x, also relative O(1/T).

Critical errors: []

Gaps: []

### 42. UNIFORM_SUMMATION_SUPPLEMENT.md Sections 4–5

Role: quadratic_dependencies. Status: checked.

- C_(l−2)−C_l=(2/R)(1+O(1/l)) and |C_j−C_l|≤M(l−j+1) follow from the stated asymptotic, with all finite exceptional indices absorbed into constants.
- Normalizing lower j=m−2n terms by B_l gives the uniform bound M(2n+3)(4T²)^−n exp(ms); its complete sum is O(T^−2 exp(ms)).
- The exact identity (2l−3)c_(l−2)/(2l−3)!!=1/(l−2)! gives ideal DK=−4Az² e^(zT)/R with common negative phase.
- Summation of 1/(m+2) coefficient corrections uses ∫_0^1 t e^(ut)dt≤e^u/u, which is valid for positive u.
- The E error is O(e^x/T), and the full lower-j remainder is O(e^x/T²), so all tails are controlled and DK has the claimed relative O(1/T) error.
- The nonzero K leading term justifies dividing to obtain DK/K for all sufficiently large T.

Critical errors: []

Gaps: []

### 43. UNIFORM_SUMMATION_SUPPLEMENT.md Sections 6–7

Role: quadratic_dependencies. Status: checked.

- The full highest-term ratio contains exactly E_(l−2)^0(T)/E_l^2(T). Its omission in the frozen abbreviated exposition is explicitly corrected.
- The proof in Sections 4–5 does not require a saddle-window restriction and independently establishes the two asymptotics.
- No control of K#(iT), D K#(iT), the quadratic bracket or output noncancellation is imported from the carrier estimates.
- No substantive critical error or unresolved gap was detected in this assigned composite proof scope, subject to the separate H dependency verification.

Critical errors: []

Gaps: []

### 44. First-order construction §1: radii, base field and theorem scope

Role: first_order_dependency. Status: checked.

- The exact rational brackets isolate positive simple j1 zeros: g(r)=sin r-r cos r, g'(r)=r sin r; derivative has fixed nonzero sign throughout each initial bracket and endpoint signs are opposite.
- These are the first two positive roots: g is increasing and positive on (0,pi), then strictly decreasing on (pi,2pi), increasing on (2pi,3pi), with one zero in each latter interval. The given brackets lie in these intervals.
- At a positive g-root, j1'=g'/r^2 is nonzero. Thus kappa_a,kappa_b are real and nonzero.
- The plane-wave integral differentiated with respect to x_x and x_y gives density (omega_x+i omega_y)/(4 pi i), with the stated j1 Psi normalization.
- U0 vanishes on both spheres and is entire; zero scattered field satisfies the exterior Dirichlet problem uniquely.
- The theorem is only equality of first far-field derivatives for small real epsilon; it does not assert exact equality at nonzero epsilon.

Critical errors: []

Gaps: []

### 45. First-order construction §2: physical boundary derivative

Role: first_order_dependency. Status: checked.

- At a base sphere, d_epsilon U_epsilon((R+epsilon f_R)theta)=W(Rtheta)+f_R partial_r U0(Rtheta)=0 gives W=-kappa_R f_R Psi.
- The incident derivative of (1-epsilon)U0+epsilon exp(ix_z) is exp(ix_z)-U0, hence W=exp(ix_z)+V-U0 with outgoing V.
- Subtracting U0 does not change either boundary trace because j1(a)=j1(b)=0.
- A single outgoing V satisfying both complete boundary equations is identified with both physical scattered derivatives by exterior Dirichlet uniqueness.
- Kirsch source checking is separately recorded; the proof's fixed-domain linear right-hand side permits the smooth Herglotz base and linear incident perturbation.

Critical errors: []

Gaps: []

### 46. First-order construction §3: angular ansatz, identity and two-radius system

Role: first_order_dependency. Status: checked.

- Q_l e^(2i phi)=(theta_x+i theta_y)^2 P_l''(t) is a global smooth spherical harmonic of degree l, so coordinate poles do not invalidate the ansatz.
- The Legendre ODE gives Q_l=2tP_l'-l(l+1)P_l. Telescoping P_l' and the tP_j recurrence yield top coefficient -l(l-1) and lower coefficients 2(2j+1) at matching parity.
- Thus B is the actual multiplication coefficient operator for (1-t^2) sum Y_l P_l'', including j=0,1 outputs.
- At a, X=conj(BY)-p(a) makes the azimuth-zero trace conjugate to the azimuth-two amplitude.
- At b, imposing the same equality and conjugating once yields B diag(tau)Y-diag(conj(tau))BY=d(b)-diag(conj(tau))d(a), with no change of phase or conjugation.
- Only azimuthal orders 0 and 2 are needed to construct a sufficient response; no completeness claim about arbitrary velocities is used.

Critical errors: []

Gaps: []

### 47. First-order construction §4: tridiagonal reduction and low rows

Role: first_order_dependency. Status: checked.

- Dividing row j by 2(2j+1) gives the displayed L_j, with d_j*=j(j-1)/(2(2j+1)).
- For l>j the tail difference L_(j-2)-L_j contributes (conj(tau_j)-conj(tau_(j-2))) S_(j+2). The l=j term contributes e_j Y_j; local diagonal terms contribute d_j* delta_j Y_j-d_(j-2)* delta_(j-2)Y_(j-2).
- Substituting Y_j=S_j-S_(j+2) collects exactly the displayed three coefficients of e_j H, proving equation (4.5).
- d_0*=d_1*=0 legitimately removes S_0,S_1; row j=2 recovers the relation between L_0 and L_2, and row j=3 between L_1 and L_3.
- HS=q alone fixes residuals only up to two parity constants. The later limit L_j -> 0 removes both constants; the proof does not discard the original low-degree equations.

Critical errors: []

Gaps: []

### 48. First-order construction §5.1–§5.3: Hankel and regular-Bessel estimates

Role: first_order_dependency. Status: checked.

- Every coefficient in the finite Hankel-square identity is positive for z>0. Its m=l coefficient is D_l^2, giving the lower bound.
- Writing p=l-m, the successive normalized-term ratio is the displayed rational expression and is bounded by 2z^2/(p(l+1)); summing the exponential majorant and taking square roots gives the upper bound.
- The integral formula for j_l has factor z^l/(2^(l+1)l!); evaluating the beta weight integral gives 1/(2l+1)!!, so |j_l(z)| <= z^l/E_l for every real z>0.
- The primary DLMF identity and recurrence checks are assigned to the root auditor; no prior PASS is used.

Critical errors: []

Gaps: []

### 49. First-order construction §5.4–§5.7: denominator and small imaginary-part bounds

Role: first_order_dependency. Status: checked.

- From (5.1), |tau_j|/|tau_(j-2)| <= xi^2 exp(b^2/(j+1)+a^2/(j-1)); replacing xi<3/5,b<8,a<5 gives a decreasing upper bound in j>=128.
- Fresh Arb verifies that upper bound at j=128 is <3/4 and exp(-25/127)>4/5. The reverse triangle inequality therefore gives |e_j| > xi^(j-1)/5.
- Writing Im(h_b/h_a) explicitly and using |y|<=|h| gives the two terms in (5.6). They are bounded by 2 xi^(l+1) H_l* [1+xi^(2l+1) exp(64/(l+1))] and then 8 xi^(l+1) H_l* for l>=126.
- Dividing by the e_j bound gives 40 xi^2 H_j* <15 H_j* and 40 H_(j-2)*; the indices exactly cover all needed tails and omitted finite-to-tail entries.

Critical errors: []

Gaps: []

### 50. First-order construction §5.8–§5.9: all-index tail operator norm

Role: first_order_dependency. Status: checked.

- The absolute row sum of H-I is bounded by (1+2d_j*)|delta_j/e_j|+2d_(j-2)*|delta_(j-2)/e_j|.
- Using d_j*<=j/4 gives 15(1+j/2)H_j*+20(j-2)H_(j-2)*. Since H_j*<=H_(j-2)* here, this is <=30j H_(j-2)*.
- The exact ratio H_(l+1)*/H_l*=64/((2l+1)(2l+3)) implies j H_(j-2)* decreases for every integer j>=130, not only sampled indices.

Critical errors: []

Gaps: []

### 51. Certificate source: root enclosure and Hankel evaluation

Role: first_order_dependency. Status: checked.

- The source was extracted only from the current prompt, without modifying supplied originals. Its exact replay used the required installed interpreter and existing flint.
- fmpq endpoints remain exact through 320 bisections. The initial derivative sign and opposite signs are strict Arb tests; unresolved signs raise an error instead of being accepted.
- The arb interval constructor encloses midpoint and radius; all exact roots remain inside the propagated root boxes.
- h0 and h1 agree with outgoing spherical j+i y initial values; the recurrence propagates interval enclosures across the entire root boxes.
- The e_j nonzero assertions cover every j=2,...,129 through the two parity blocks.

Critical errors: []

Gaps: []

### 52. Certificate source: finite inverse and elementary bounds

Role: first_order_dependency. Status: checked.

- The program constructs exactly H_F, two 64x64 principal blocks, including the specified diagonal and off-diagonal signs and scales.
- Acb matrix inversion returned finite rigorous enclosures; all 128 inverse row sums passed the strict <1000 tests. This is validated interval computation, not a floating residual.
- All three exponential constants and the exact rational 30*130*H_128* < 10^(-200) passed.
- The fresh certificate parsed identically to the supplied JSON. Replay exit code was 0; stderr was empty.
- Replay proves only the finite checks and constants. Infinite invertibility additionally requires the analytic tail norm argument.

Critical errors: []

Gaps: []

### 53. First-order construction §6: finite-to-infinite inverse bridge

Role: first_order_dependency. Status: checked.

- H0 is the direct sum of H_F and the infinite identity; therefore it is boundedly invertible on ell-infinity with norm <1000.
- For rows j>=130, H-H0=H-I has row sum at most 30*130*H_128*. The lower couplings from rows 130/131 to F are already included in those tail rows.
- For rows 128 and 129, the only omitted entries are upper couplings bounded by 15(1+j/4)H_j*. At j=128 this is 495H_128*<3900H_128*, and at j=129 monotonicity gives a smaller bound.
- Every other finite row is identical in H and H0, so ||H-H0||<10^(-200) on ell-infinity.
- H=H0[I+H0^(-1)(H-H0)] and the latter perturbation has norm <10^(-197)<1/2. The convergent Neumann series proves the full inverse norm <2000.

Critical errors: []

Gaps: []

### 54. First-order construction §7.1–§7.2: forcing and solution decay

Role: first_order_dependency. Status: checked.

- Cancellation of 2j+1 in R_j is exact. The Bessel and denominator bounds imply |q_j|<=C*16^j/(2j-3)!!; b/xi<16 and the remaining terms are smaller.
- The finite forcing entries are finite because e_j !=0. Thus q belongs to ell-infinity.
- S=H^(-1)q is the unique bounded solution. Each tail row gives |S_j-q_j|<=30j H_(j-2)*||S||_infinity.
- Both terms in |S_j|<=|q_j|+30jH_(j-2)*||S|| decrease faster than every geometric sequence. Hence S and Y=S-shift_2(S) do too.
- Absolute telescoping of Y reconstructs S; polynomial factors and geometric-tail bounds preserve this decay for BY and for X=conj(BY)-p(a).

Critical errors: []

Gaps: []

### 55. First-order construction §7.3: convergence, radiation and residuals

Role: first_order_dependency. Status: checked.

- The finite coefficient formula for P_l and each fixed derivative has at most geometric growth on each compact complex t-set. Supergeometric coefficients therefore make K_a,K_b entire, with termwise derivatives.
- The tau_l bound is geometrically decreasing for large l. For a<=r<=M, (5.1) gives a geometric bound for h_l(r)/h_l(a), and the derivative recurrence adds polynomial degree factors at each fixed derivative order.
- Thus the V series converges with all spatial derivatives to r=a and solves Helmholtz there and outside.
- The smooth boundary trace has a unique outgoing spherical Poisson solution. Its modal coefficients are exactly those in V, identifying V and proving radiation without a nonuniform large-r interchange.
- The established coefficient decay forces every L_j ->0; (4.5) makes L_j constant along each parity, so all original rows, including j=0,1, vanish.

Critical errors: []

Gaps: []

### 56. First-order construction §8: real analytic velocities and both poles

Role: first_order_dependency. Status: checked.

- Using W0=conj(W2), the trace equals |Psi|^2 conj(K)+Psi^2 K=2 Psi Re(Psi K).
- f_R=-2 Re(Psi K_R)/kappa_R is real-valued and real analytic in global Cartesian angular coordinates.
- At each polar zero of Psi, f_R=0. The complete trace identity remains valid there and vanishes quadratically, so no division by a zero base derivative is used.
- Multiplying the formula for f_R by -kappa_R Psi gives the exact boundary condition on the entire sphere.

Critical errors: []

Gaps: []

### 57. First-order construction §9–§11: legitimate shape path, scaling and scope

Role: first_order_dependency. Status: checked.

- Bounded analytic velocities and the fixed positive gap b-a imply positive radii and strict nesting for all sufficiently small real |epsilon|; radial graphs have smooth boundaries and connected exteriors.
- W=exp(ix_z)+V-U0 has the correct incident derivative, both full boundary conditions and the same outgoing correction.
- Shape differentiability plus exterior uniqueness identifies V with each scattered derivative. Applying the construction to -f gives the negative-epsilon side as well.
- Rotation and x->kx scale physical radii and velocities by 1/k and preserve the theorem for k>0 and d in S2.
- For additive incidence the derivative is W_p, while interpolation subtracts U0 and its radial derivative kappa_R Psi. The proof explicitly retains this difference for second-order use.
- Claims of an exact nonlinear pair, continuation to epsilon=1, or original inverse-obstacle resolution are expressly excluded.

Critical errors: []

Gaps: []

### 58. Far-field topology addendum: fixed collar and incident perturbation

Role: first_order_dependency. Status: checked.

- A smooth radial velocity admits a compactly supported real C2 ambient extension. Choosing the observation sphere beyond the support makes the pullback identity on a whole fixed collar.
- Pulled-back H1 derivative convergence therefore gives ordinary H1 convergence of the scattered remainder on that collar.
- The fixed-domain variational operator is invertible and varies continuously under small deformations; its incident right-hand side is linear. This proves continuity for the scattering response to the added incident direction and justifies its addition to the shape derivative.
- No normal derivative convergence is inferred on a moving boundary.

Critical errors: []

Gaps: []

### 59. Far-field topology addendum: trace, DtN and C^m far field

Role: first_order_dependency. Status: checked.

- The fixed smooth trace map sends the H1-small collar remainder to an H^(1/2)-small sphere trace.
- The outgoing spherical DtN has multipliers h_l'(R)/h_l(R)=O(l), hence is bounded H^(1/2)->H^(-1/2). Real positive h_l has no zero by the j,y Wronskian, so no interior-eigenvalue restriction enters.
- Each remainder is actually outgoing exterior to the fixed sphere; its Neumann trace is therefore the DtN of its Dirichlet trace.
- Green's formula has the displayed sign for the outward normal of the enclosed ball and normalization 1/(4pi).
- Observation-direction derivatives of every fixed finite order produce smooth kernels with uniformly bounded Sobolev dual norms on compact S2. The displayed bound follows by duality, giving convergence in each C^m norm.
- Subtracting the two derivatives, whose outgoing V is identical and whose base scattered fields vanish, gives o(|epsilon|) in every fixed C^m norm. Uniform constants over all m are not asserted.

Critical errors: []

Gaps: []

### 60. Higher-order asymptotic note: fixed-argument radial asymptotics

Role: first_order_dependency. Status: checked.

- The j_l integral gives its positive leading coefficient times 1+O(1/l), for fixed z, uniformly on [a,b].
- The Hankel-square estimate gives |h_l(z)|=D_l z^(-l-1)(1+O(1/l)). The ratio |j_l(z)|/leading-Hankel tends uniformly to zero on 0<z<=b, so y_l cannot cross zero there for large l.
- The small-z sign of y_l is negative. Thus h_l(z)=-i D_l z^(-l-1)(1+O(1/l)) with a controlled sign, not merely a magnitude estimate.
- Taking the ratios at a,b gives tau_j=xi^(j+1)(1+O(1/j)) and e_j=xi^(j-1)(xi^2-1)(1+O(1/j)).

Critical errors: []

Gaps: []

### 61. Higher-order asymptotic note: forcing phase and exact leading constant

Role: first_order_dependency. Status: checked.

- The term conj(tau_j)j_j(a) in R_j is exponentially smaller than j_j(b) by O(xi^(2j+1)).
- R_(j-2)=(-i)^(j-2)b^(j-2)/(2(2j-3)!!)(1+O(1/j)), and R_j/R_(j-2)=O(1/j^2).
- Since (-i)^(j-2)=-(-i)^j and xi^2-1=-(1-xi^2), the two signs cancel in q_j.
- b^(j-2) xi^(-j+1)=xi beta^j/b^2. Thus q_j=C(-i)^j beta^j/(2j-3)!!(1+O(1/j)) with C=xi/[2b^2(1-xi^2)]>0.

Critical errors: []

Gaps: []

### 62. Higher-order asymptotic note: actual infinite S and Y

Role: first_order_dependency. Status: checked.

- The exact tail-row bound for |S_j-q_j| divided by the nonzero leading |q_j| is bounded by a fixed exponential times a polynomial divided by (2j-5)!!.
- This ratio is smaller than every geometric sequence, so the correction is negligible compared with 1/j.
- Consequently S_j/q_j=1+o(1/j) and S_(j+2)/S_j=O(1/j^2), through either parity.
- Y_j=S_j-S_(j+2) has exactly the displayed asymptotic (1). Multiplying the leading fixed-argument j_j(beta) by (2j+1)(2j-1) gives the equivalent formula (2).
- These are coefficients of the actual unique infinite solution, not finite-probe values or a ray-growth conclusion.

Critical errors: []

Gaps: []

### 63. Higher-order asymptotic note: exact radial residual and quadratic central load

Role: first_order_dependency. Status: checked.

- At R the azimuth-zero boundary value is (1-t^2)conj(K_R), and the azimuth-two value is Psi^2 K_R. Differentiation of outgoing modes gives L_R and the outgoing DtN contribution to P_R.
- The Wronskian j_l h_l'-j_l' h_l=i/R^2 gives j_l'-lambda_l j_l=-i/(R^2 h_l). Multiplication by (2l+1)i^l yields the stated g_R,l and P_R formula, including all plane modes.
- Multiplying f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R by P_R+Psi^2L_R yields exactly the three terms in (4). In particular conj(Psi)Psi^2=(1-t^2)Psi.
- The central m=1 coefficient divided by Psi is -(K_R P_R+(1-t^2)conj(K_R)L_R)/kappa_R; taking its imaginary part yields formula (5).
- Interpolation contributes -kappa_R f_R Psi to f_R partial_r W_p, a real multiple of Psi after sector reduction, so it is absorbed by a real second-order displacement and does not change (5).
- All factors are entire in t and expressed globally in Cartesian angular variables; this single central-sector identity does not assert full second-order solvability or noncancellation.

Critical errors: []

Gaps: []

### 64. Final dependency reconciliation and hypothesis audit

Role: root. Status: checked.

- Reviewed both independent lanes' detailed deductions and original displayed arguments, rather than accepting their verdicts as premises.
- The exact first-order root and finite inverse certificate replay has exit 0 and matches supplied JSON; root reconstruction confirms every infinite-tail and finite-to-tail norm inequality. Thus the initial pending bounded-S/full-inverse dependencies are discharged.
- The actual Y phase and constant are independently derived from q and S-q; this discharges the pending radiation-asymptotic dependency.
- All paired-mode kernel and central-range arguments use the required smoothness/divisibility hypotheses. Their finite blocks are supported by the full inverse, not by finite nonsingularity alone.
- Primary source matches discharge DLMF and Kirsch dependencies. The pre-submitted all-index supplement discharges the frozen abbreviated E-ratio omission.
- The first-two-root and real-radius hypotheses are used in root geometry, inverse certificate, transfer estimates and nonzero positive asymptotic constants. No missing use suggests an unproved implication.
- No actual N noncancellation or original conjecture resolution is required by or inferred from the six-point theorem.

Critical errors: []

Gaps: []

## reference_checks

### 1. Main proof §§3,5–6; first-order construction §5; companion range §9

Role: root. Status: matched_and_applicable.

referenced_statement: NIST DLMF 10.49.17–18: for nonnegative integer l and positive real r, |h_l^{(1)}(r)|^2=j_l(r)^2+y_l(r)^2=sum_{m=0}^l [(2m)!(l+m)!/(2^{2m}(m!)^2(l-m)!)] r^{-2m-2}, where h_l^{(1)}=j_l+i y_l.

context_expansion: DLMF uses nonnegative integer degree n and spherical, not cylindrical, j_n,y_n. Equations 10.49.17–18 have precisely the coefficient (2m)!(n+m)!/[2^(2m)(m!)^2(n-m)!] and m=0,...,n. At positive real radii j,y are real, so j^2+y^2=|j+iy|^2; this identification would not apply unchanged to complex radii.

arxiv_comparison: Returned large-order cylindrical Hankel asymptotics, a Lambert-series identity and a Heun identity; none is the referenced finite spherical square identity.

application_check: The proof keeps R positive real. Positivity and the m=l term yield the lower bound; the displayed successive coefficient ratio yields the exponential upper bound. This source does not assert the new H inverse or any nonlinear conclusion.

Source: [primary reference](https://dlmf.nist.gov/10.49.E17)

Source: [primary reference](https://dlmf.nist.gov/10.49.E18)

Source: [primary reference](https://dlmf.nist.gov/10.47)

Critical errors: []

Gaps: []

### 2. Main proof §§1,3,5; first-order construction and supplied certificate recurrences

Role: root. Status: matched_and_applicable.

referenced_statement: NIST DLMF spherical Bessel Wronskian and recurrences: j_l(r)y_l'(r)-j_l'(r)y_l(r)=1/r^2 for r>0; f_{l+1}(r)=(2l+1)f_l(r)/r-f_{l-1}(r); f_l'(r)=f_{l-1}(r)-(l+1)f_l(r)/r, for f=j,y,h^{(1)}. Initial values j_0=sin r/r, j_1=sin r/r^2-cos r/r, y_0=-cos r/r, y_1=-cos r/r^2-sin r/r.

context_expansion: DLMF 10.50.1 uses W{j,y}=jy'-j'y=z^-2. Equations 10.51.1–2 apply to spherical j,y,h^(1),h^(2); the first derivative form is for l>=1, with finite l=0 handled by initial formulas. The outgoing convention h^(1)=j+i y matches the proof and its e^(ir) leading behavior.

arxiv_comparison: Returned order derivatives of cylindrical Bessel functions, generalized Fourier transforms and a spherical integral identity; these do not match the stated identities.

application_check: Initial j_0,j_1,y_0,y_1 and certificate recurrence agree. Exact algebra gives lambda-mu=-1/(R^2yh), Im(lambda)=1/(R^2|h|^2), g-g^0=(2l+1)i^l j/(R^2yh), and the signs used for G and current/phase formulas.

Source: [primary reference](https://dlmf.nist.gov/10.49.E3)

Source: [primary reference](https://dlmf.nist.gov/10.49.E5)

Source: [primary reference](https://dlmf.nist.gov/10.49.E6)

Source: [primary reference](https://dlmf.nist.gov/10.50.E1)

Source: [primary reference](https://dlmf.nist.gov/10.51.E1)

Source: [primary reference](https://dlmf.nist.gov/10.51.E2)

Critical errors: []

Gaps: []

### 3. Companion range proof §2 and main proof imaginary-ray polynomial bounds

Role: root. Status: matched_and_applicable.

referenced_statement: NIST DLMF 14.7: for nonnegative integer n,m with m<=n, the associated Legendre function with Condon–Shortley convention is P_n^m(t)=(-1)^m(1-t^2)^{m/2}(d^m/dt^m)P_n(t) for -1<t<1.

context_expansion: On -1<t<1 the DLMF object is the Ferrers function with Condon–Shortley sign, distinguished from off-cut associated Legendre functions. For integer degrees its formula is (-1)^m(1-t^2)^(m/2)P_n^(m)(t). The proof uses precisely this real spherical-angle convention, factoring s or s^3 before analytic continuation of the remaining polynomials.

arxiv_comparison: Returned Jacobi derivative identities; no exact referenced Ferrers formula was returned.

application_check: The conventions P_n^1=-sP_n' and P_n^3=-s^3P_n''' match. The all-degree angular formula is then derived internally, and the finite rational checks are only transcription evidence.

Source: [primary reference](https://dlmf.nist.gov/14.7.E8)

Critical errors: []

Gaps: []

### 4. First-order construction §2, §9 and far-field topology addendum

Role: first_order_dependency. Status: checked.

referenced_statement: Kirsch (1993), The domain derivative and two applications in inverse scattering theory, Theorem 2.1: For a C2 boundary Gamma and real C2 vector deformation A, the domain derivative of the sound-soft scattered far-field map exists and is the far field of the outgoing exterior Helmholtz solution u' with trace -(A dot nu) partial_n u0. The proof establishes fixed-domain H1 convergence of material difference quotients, with the Eulerian correction u'=material derivative-A dot grad u0.

context_expansion: The primary statement uses a fixed incident plane, C2 boundary, real C2 deformation and H2_loc base total field; its proof treats dimension three. Smooth spheres and the entire base meet these conditions. The supplied Herglotz/incident extension follows through the same linear variational right-hand side; it is not attributed to a stronger theorem statement. The added fixed-sphere trace/DtN kernel estimate proves each C^m norm.

arxiv_assessment: Returned results concern different media, boundary conditions, dimensions or inverse problems. None was accepted as the cited Kirsch theorem.

source_evidence: Downloaded primary PDF HTTP200, 596291 bytes, SHA256 626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34; pp82–88 extracted by installed Poppler; p83 independently rendered and visually checked.

Source: [primary reference](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)

Critical errors: []

Gaps: []
