# Independent verification result

Terminal verdict: PROVED

Scope: the submitted abstract operator existence theorem only.
Run: 20260908T215107Z_1fa7b0dd084e
RH_MODE: AUDIT_RH
Model policy: gpt-6-astra / ultra; both bounded review helpers used this exact pair.
History visibility: supplied theorem and proof, current-run records, and named primary reference. Prior verdicts and frozen constructions were not premises.

The submitted proof passes the strict JSON acceptance rule: no critical errors and no gaps. The result does not promote any canonical project claim or alter the original obstacle uniqueness state.

## Theorem and hypotheses

For every fixed k>0 and d in S², the explicit operators on L²(S²,dσ), with area 4π, satisfy all six properties in the supplied statement for every real q>0. In particular they have full analytic smoothing kernels, exact reciprocal and unitary identities, strict negative real quadratic forms, an isolated nonzero common column at (k,d), joint derivative of complex rank three, and the stated distinction between distribution and L² kernels.

The positivity and spectral arguments are made at real q. Frequency holomorphy is local around each q>0. No upper-half-plane or entire-frequency condition is added.

## Dependencies

The proof uses spherical-harmonic completeness and the addition formula, normal convergence of holomorphic series, distribution theory on a compact smooth manifold, the point-supported distribution structure theorem, bounded self-adjoint functional calculus, the compact normal spectral theorem, range/adjoint orthogonality, and finite-dimensional compactness for the derivative lower bound.

All construction-specific hypotheses for these results were checked in the sequence below. Colton's paper supplies contextual normalization only; it is not a premise proving the constructed families' properties. The two bounded reviews are supporting audits, not substitutes for the root's dependency reconstruction.

## Ordered proof checks

### Statement and proof preamble

- Hypothesis: Fixed arbitrary k>0 and d∈S².
- Hypothesis: X=L²(S²,dσ) with area 4π, inner product linear in its first variable.
- Hypothesis: q ranges over all positive real frequencies; only local frequency analyticity is required.
- Hypothesis: Full infinite-dimensional kernels and distribution extensions are required; no physical realization is asserted.
1. Proof is usable mathematical markdown with ten ordered sections.
2. k sets the sole matching frequency and stays positive to make 1/q locally analytic and nonzero; d fixes poles and axial sectors.
3. The quantifiers over q, incident e, nonzero L² inputs, complexified three-parameter derivative, and every integer m≥0 are preserved.
4. The physical boundary is a scope limitation, not a missing hypothesis or a demanded conclusion.

### 1. Harmonics, distributions and an analytic positive kernel

1. a_l=e^{-l(l+1)}>0 with a_0=1 gives bounded positive self-adjoint injective A of norm 1.
2. The degree projectors are real, symmetric and parity invariant; therefore A commutes with rotations and the antiunitary J.
3. Polynomial-growth distribution coefficients multiplied by a_l give convergence in every Sobolev norm and C∞; no Dirac mass is treated as an L² vector.
4. On complex-quadric compacts, spherical polynomial growth is at most exponential in l, which Gaussian a_l dominates, including every fixed derivative.
5. For general diagonal coefficients bounded by C a_l, the sum over m has the same bound by complex addition/Cauchy-Schwarz estimates; the later coefficients depend only on l.
6. The Hermitian distribution pairing in (1.1) is absolutely convergent and positive definite.
7. For harmonic truncations bounded in a fixed H^{-r}, smooth first-factor convergence and distribution convergence justify the two-factor pairing limit.
8. The same truncation argument proves nonnegative distribution forms for every later positive smoothing T; strictness on distributions is asserted only where (1.1) supplies it.

### 2. Infinite analytic baseline and its reciprocal adjustment

1. H=e^{-iαA} is unitary; H^{-1}=H*=I+analytic smoothing acts invertibly on distributions. JHJ=H* follows from antiunitary conjugation.
2. The coefficients |e^{±iαa_l}−1|≤αa_l ensure full angular holomorphy of H−I and H*−I.
3. J swaps the two rank-one terms of P because Ju+=u− and the L± transformation has the displayed conjugation; P commutes with J and axial rotations.
4. The harmonic norm sum and geometric-series bound 272/225<2 are valid, as are ||L±||²=4π/3 and ||P−I||≤2α√(2/3)<1/5.
5. The Neumann bound yields ||P^{-1}||<5/4. The displayed distribution inverse is a genuine two-sided inverse: its kernel consists of smooth vectors and then vanishes by L² injectivity.
6. P^{-1}−I has range in span(u+,u−) since C preserves that span, and has analytic functional coefficients; the corresponding adjoints/inverses have analytic finite-rank corrections.
7. Commutation with an antiunitary involution is preserved by adjoints and inverses.
8. L±(δ±)=1, L∓(δ±)=0 give (2.3). Hδ−−Pδ−=−2i sin(αA)δ− has nonzero l=0 coefficient.

### 3. A positive operator with its full distribution nullspace

1. Each multiplier is real for real q. The odd weights x,y each appear twice, and the other weights are even, so K0 is positive self-adjoint and J-real.
2. The pair xAx+yAy is invariant under axial rotations because A commutes with rotations and the two weights transform by an orthogonal 2×2 matrix; all other terms are axisymmetric.
3. The fixed congruence B=P^{-*}K0P^{-1} preserves positivity, self-adjointness, J-reality, axial symmetry, smoothing and angular holomorphy. Rational q-dependence is holomorphic away from k±i.
4. The inequality (1+|s|)^2≤2(1+s²) verifies the displayed multiplier bound, yielding ||K0||≤4ε and ||B||<16ε using ||P^{-1}||<2.
5. For K0g=0, its distribution quadratic form is a positive scalar times a finite sum of the strictly positive forms (1.1) applied to w_jg, so every w_jg vanishes. The converse follows immediately.
6. For s≠0, w4=s forces g=0. At s=0, xg=yg=0 forces support in their joint zero set {±d}.
7. In the local coordinates x,y at each pole, the finite Dirac derivative expansion and multiplication identities eliminate every positive-order derivative, leaving exactly span(δ+,δ−); w3 also kills these.
8. Since P^{-*} is distribution-invertible, ker B=P ker K0. Nonzero linear combinations Pδ± retain at least one Dirac singularity, so they cannot lie in L²; hence B is L²-injective at k as well.

### 4. The exponential and extension of its invertible factor

1. E=e^{-iB} is unitary for real q because B is bounded self-adjoint.
2. Writing B^n, n≥2, as the first analytic row, bounded middle B^{n−2} and last analytic column bounds the continued kernel and each fixed angular derivative on compacts by C²||B||^{n−2}; factorial sums give full angular holomorphy and local joint frequency holomorphy.
3. ψ is entire after filling ψ(0)=−i, and E−I=ψ(B)B=Bψ(B) follows by its norm-convergent power series.
4. No scalar zero of ψ lies on [0,4/25], so continuous functional calculus makes ψ(B) invertible on L² even though zero lies in the spectrum of B.
5. ψ(B)+iI is analytic smoothing. For T=aI+C the proposed distribution inverse satisfies T(T^{-1}v)=v exactly; any distribution kernel vector is smooth and therefore zero. The correction is smooth since an L² solution h to Th=Cv/a satisfies ah=Cv/a−Ch.
6. Fixed Sobolev bounds for C and the L² inverse give continuity of the distribution inverse and validate the displayed distribution kernel equality.
7. sin B is smoothing and nonnegative on L²; its form extends nonnegatively to distributions by the bounded harmonic truncations already specified in Section 1.
8. With the linear-first Hermitian pairing, Im⟨(E−I)v,v⟩=−⟨sin B v,v⟩. For nonzero L² v the sign is strictly negative, since sin has no positive zero below ||B|| and ker B=0.

### 5. Unitarity, full optical identities and local analyticity (direct construction)

1. H² and HEH are products of bounded unitary operators; no commutation of H with E is required.
2. Expanding their differences from I into analytic smoothing factors preserves full kernels holomorphic on the product of complex quadrics; q^{-1} is analytic near every q>0.
3. JHJ=H* and JEJ=E* imply JS_jJ=S_j* because the sandwich order reverses to the same H*,E*,H* order.
4. The conjugation of the scalar 2π/(iq) under J agrees with that under the adjoint; hence JF_jJ=F_j*, whose full-kernel equation is f_j(ω,e)=f_j(−e,−ω).
5. Expanding both S_j*S_j=I and S_jS_j*=I yields F_j−F_j*=iq F_j*F_j/(2π)=iq F_jF_j*/(2π), with the stated sign and constants.
6. These equalities give normality; smoothing on the compact sphere gives compactness.
7. At the diagonal the left side is 2i Im f_j(e,e); the F_j*F_j diagonal is ∫|f_j(ω,e)|²dσ, giving q/(4π) exactly.
8. The Colton paragraph is contextual only; no exterior-domain or boundary theorem is imported into the abstract construction. Its source statements will be checked separately after the sequential pass.

### 6. Exactly one equal full column

1. The full-column difference is H(E−I)Hδ_e, and distribution invertibility of H and ψ(B) reduces its vanishing exactly to Hδ_e∈P ker K0(q).
2. For q≠k that kernel is zero. At k, Hδ_e retains a unit Dirac mass at e, while elements of P span(δ+,δ−) have only the two possible pole masses. Equality therefore forces e=±d.
3. Comparing coefficients at both poles fixes the corresponding linear combination to Pδ+ or Pδ− with coefficient 1; (2.3) and the nonzero sine calculation select precisely e=d.
4. The l=0 coefficient of (H²−I)δ_e is nonzero for every e, proving all F1 columns and the common column are nonzero.
5. If S2δ_e=δ_e then (E−I)Hδ_e=(H*−H)δ_e. Both sides are smooth so pairing against Hδ_e is defined.
6. The linear-first harmonic calculation gives (e^{iαa_l}−e^{-iαa_l})e^{iαa_l}=e^{2iαa_l}−1, with imaginary part sin(2αa_l); Gaussian decay ensures absolute convergence.
7. Every sine is positive and the degree-zero term is positive, contradicting the nonpositive distribution form (4.2). Hence all F2 columns are nonzero.

### 7. Individual injectivity, infinite rank and strict phase sign

1. All eigenvalues e^{-2iαa_l}−1 are nonzero, so S1−I is injective on L² and infinite rank.
2. For S2f=f and w=Hf≠0 the identity Ew=H^{-2}w is exact; its two imaginary quadratic forms have opposite signs, so no such vector exists.
3. Compact normal F_j satisfy ker F_j*=ker F_j=0; the standard range orthogonality identity gives dense range. Injectivity from infinite-dimensional X rules out finite rank.
4. Expanding HEH−I=H(E−I)H+(H²−I) gives the stated bound <9/25; no invalid commutativity assumption is used.
5. For principal |λ|≤π, monotonicity of sin(|λ|/2) and sin(1/5)≥1/5−(1/5)^3/6>9/50 turn that bound into |λ|<2/5.
6. For a hypothetical nonnegative eigenphase, Ew=e^{iλ}H^{-2}w and every angle λ+2αa_l lies strictly between 0 and 3/5. The positive imaginary form contradicts (4.2). Eigenvalue 1 was already excluded.
7. Apply the compact normal spectral theorem to S2−I (equivalently F2), whose kernel is zero, to obtain a complete orthonormal eigenbasis; no compactness of S2 itself is assumed.
8. The real part of 2π(e^{iλ}−1)/(iq) equals (2π/q)sin λ. Since q>0 and all eigenphases are strictly negative in the displayed small interval, the bounded basis expansion gives a strictly negative real quadratic form for every nonzero input.
9. The same sign computation for λ=−2αa_l proves the F1 assertion; no uniform negative spectral gap is required.

### 8. The full joint derivative has rank three

1. e(u,v) is a valid local sphere chart near d; δ'_z is a nonzero order-one point distribution for every nonzero complexified tangent vector z.
2. P^{-1}Hδ_d=δ+ follows from (2.3), giving Y(k,d)=0.
3. φ± are axisymmetric and their tangent differentials vanish at d. Their linear evaluations vanish on the m=±1 sectors, so P and P^{-1} are identity there. H preserves these sectors, proving (8.1).
4. Differentiating K0 at s=0 applied to δ+ gives ε M_{1−t²}Aδ+: the right weights vanish, only the right w3 derivative has a nonzero left weight, and the w4 contribution is quadratic in s.
5. P^{-*} is injective and axial-invariant. The analytic function Aδ+ has a nonzero degree-zero coefficient; multiplication by 1−t² cannot annihilate it on the connected sphere. Thus ∂qY is a nonzero m=0 function.
6. The tangent derivative is P^{-*}K0Hδ'_z in m=±1. If zero, the exact distribution kernel from Section 3 would put Hδ'_z in span(δ+,δ−), contradicting its first-order singularity unless z=0.
7. The direct sum of azimuthal sectors separates the nonzero frequency derivative from the complex two-dimensional tangent image, so the complexified derivative rank is exactly three.
8. In the product Hψ(B(q))Y the derivative of the factor is multiplied by Y(k,d)=0. The remaining factor is injective on distributions, hence on the smooth derivative outputs. The normalization contributes only its nonzero value 2π/(ik).
9. Joint kernel holomorphy supplies C^m Taylor differentiability for every m. The injective real three-dimensional derivative has a positive minimum norm on the unit sphere; the little-o remainder is absorbed locally.
10. The local chart distance is comparable with chord distance |e−d|, and the neighborhood can be restricted to q>0; this yields precisely each claimed C^m lower bound.

### 9. Distribution kernel versus L² range of the difference

1. Factorization and distribution inverses yield exactly ker(F2−F1)=H^{-1}P ker K0, proving (9.1) at every real q>0.
2. The image of span(δ+,δ−) under invertible H^{-1}P has complex dimension two and contains δ_d because H^{-1}Pδ+=δ_d.
3. H^{-1}P is I plus analytic smoothing, so every nonzero combination retains at least one nonzero pole Dirac singularity. The distribution kernel has no nonzero L² element.
4. Therefore F2−F1 is L²-injective at every q>0. From D*=JDJ and bijectivity of J, its adjoint also has zero kernel, giving dense range.
5. The proof correctly avoids inferring or using normality of this difference.

### 10. Complete theorem and physical boundary

1. The explicit formulas (2.1), (3.1), and (5.1) work for each fixed k>0 and d, without any finite angular cutoff.
2. Properties 1–2 follow from Sections 1–5; property 3 from Sections 5–7; property 4 from Section 6; property 5 from Section 8; property 6 from Section 9.
3. No physical obstacle, exterior PDE solution, boundary trace, upper-half-plane resolvent property, or original uniqueness conclusion is inferred.
4. Every assumption in the supplied statement has its intended role; local frequency analyticity is never upgraded to an entire-frequency or causal condition.
5. Subject to completing the contextual source verification, the sequential mathematical pass identifies no critical error, gap, or first unsupported implication within the abstract theorem.

## Reference verification

The mandatory arXiv theorem search returned no matching Colton statement. The required built-in web fallback located the supplied primary PDF. Absence of an arXiv match was not treated as evidence of falsehood.

The normalization and formula numbers match: (3–1) gives reciprocity; (3–3) defines the far-field integral operator; Lemma 3.3 is the bilinear optical identity; Theorem 3.4 and (3–5), (3–6) give compact normal F and the two product identities; the following paragraph defines unitary S. The actual source context is exterior Helmholtz scattering with a C² obstacle boundary, outgoing scattered field, and zero total Dirichlet trace on the whole boundary. The cited results contain no realization converse. See [Colton, MSRI Publications 47 (2003), Sections 2–3](https://library.slmath.org/books/Book47/files/colton.pdf).

## First unproved or false line

None within the submitted abstract theorem.

Outside that theorem, the first unproved bridge toward a physical counterexample is: constructed abstract operator families → realization by admissible obstacles with full exterior Helmholtz, outgoing, and boundary-trace properties. This bridge is not asserted in the submission and is not required for its acceptance.

## Scope limitations

This audit establishes the correctness of the submitted mathematical proof in its stated abstract scope. It supplies no obstacles, exterior local Helmholtz fields, outgoing scattered fields, full Dirichlet boundary traces, or physical counterexample. The original obstacle uniqueness goal remains unresolved. No formal proof-assistant certificate or numerical certificate is claimed.

## Reproducibility

1. Use the unchanged input in prompt.md, SHA-256 C5E21CFAC3C155B8AAF9C2FAE4BD5924959B527A328A9EC3FBE484CC57307DE0.
2. Follow Sections 1–10 in textual order with the construction constants α=1/10 and ε=1/100. Reconstruct the exact identities listed in audit_snapshot.json; do not introduce an angular truncation.
3. Check the source formula locations in the primary PDF and the retrieval record in reference_search_arxiv.json.
4. Review DEPENDENCY_GRAPH.mmd, then verification.json. The report was validated by validate_verification_output and written by write_verification_output.
5. Check the immutable deliverables against CHECKSUMS.sha256. Mutable runtime log.md is deliberately excluded.

No mathematical computation or approximation was used. Consequently there is no numerical source program or computational certificate to reproduce. The raw analytical records are audit_snapshot.json and the memory channels for this run. All newly created files remain in the isolated verification workspace.

