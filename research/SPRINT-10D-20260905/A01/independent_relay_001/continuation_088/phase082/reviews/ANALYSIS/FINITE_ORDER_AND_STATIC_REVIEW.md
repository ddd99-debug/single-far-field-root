# C088 independent ANALYSIS review: finite-order activation and static analytic closure

Terminal verdict: CHECKPOINT.

Independent nonauthor analysis review is complete for the two frozen statements below. No unsupported analysis implication was found within their exact scopes. The all-N proof excludes finite-order activation from the specified auxiliary radial seed; the static corollary excludes accumulating exact mixed-incidence matches inside each fixed finite-dimensional analytic geometry family. Neither resolves the original arbitrary-smooth-obstacle plane-wave problem. No external verifier acceptance or formalization is claimed.

## Frozen all-N input

`tasks/R4/FINITE_ORDER_RETURN_PROOF.md`, SHA256 `2fc2a70f68a588536653e6de0ba81d90712f5a7ad7541e930aa6b423446adcf3`.

`tasks/R4/ANALYTIC_STATIC_RETURN_PROOF.md`, SHA256 `b70e56ea010d91be41a48433ae618c9b1a640ecf67ebe2d38dabb95648497634`.

Both hashes were measured locally and both complete proofs were read. The static proof's final change explicitly names X_j={u∈H¹(Ω_j^R):γ_inner u=0} and its continuous anti-dual X_j*, replacing ambiguous H¹→H^-1 shorthand; the actual argument already used that fixed zero-inner-trace space. The full static chain below is reviewed against the corrected frozen bytes. The preliminary lead file LEAD_FINITE_ORDER_RETURN.md was read as author motivation; the reviewed final scope is R4's precise selected high-multiplicity seed, not an unbound broader claim.

The complete proof was read. The reviewer independently reconstructed the induction, the full angular-tail contradiction, and the physical incident/scattered distinction. The only suggested edit was making the already-used classical bound π<22/7 explicit; the author incorporated that before the displayed freeze. No substantive repair was supplied.

## Induction and complex-phase check

At the seed, e^(iA)q_j is a nonzero real constant on each complete spherical wall. Every graph jet is real. Thus the imaginary part of the order-n boundary identity removes exactly the unknown q_j h_(j,n) term. It does not discard the lower-order remainder, which must first be shown to have finite angular support.

The induction does prove that fact: at order zero the field and graph are radial; products of finite spherical-harmonic sums have finite degree, and radial differentiation preserves degrees. Assuming every lower field and graph jet is finite therefore makes R_(j,n) finite on both walls.

For each degree above that finite support and satisfying ℓ(ℓ+1)>k²b², the phase-imaginary field coefficient has zero traces at both shell endpoints. Its exact one-dimensional energy identity forces it to vanish on the whole shell. This tests every such degree separately; no large-ℓ asymptotic or imposed graph truncation is used. The radial ODE continues the vanishing to every r>a.

Below the first plane-activation order N, the incident derivative is radial even when α is complex. Thus every high-degree complex field coefficient is purely outgoing, c_lm h_l^(1). Its vanishing phase-imaginary part says Im(e^(iA)c_lm)j_l+Re(e^(iA)c_lm)y_l=0. The real Wronskian makes j_l,y_l independent, so c_lm=0. This step is what upgrades an imaginary-part statement to the complete complex high-mode statement; it is present and correct. Returning to the full boundary identity and dividing by nonzero constant q_j then forces the next real graph jet to be finite. The induction closes for arbitrary finite N, with an order-dependent finite cutoff.

At order N the same shell argument makes the phase-imaginary field a finite angular sum globally. Each remaining radial coefficient is a linear combination of j_l and y_l and hence O(1/r). Its exact incident decomposition instead contains Im(C exp(ikx·d))+O(1/r), where C=e^(iA)ε^(N)(0) is nonzero, even for complex ε. Along x=r d this oscillation reaches a fixed nonzero amplitude on an unbounded sequence. The contradiction is valid for N=1 and every larger finite N.

## Independent full-tail check

For a high zonal degree, write the complete field coefficient as β(2ℓ+1)i^ℓ j_l+t_l h_l. Vanishing of its phase-imaginary part forces

    t_l=−i e^(−iA)(2ℓ+1) Im(e^(iA)β i^ℓ).

One parity has |Im(e^(iA)β i^ℓ)|≥|β|/√2. The outgoing far-field coefficient for that fixed degree is (-i)^(ℓ+1)t_l/k in the e^(ikr)/r convention. Since ||P_l||²=4π/(2ℓ+1), Parseval would require a convergent sum whose terms dominate a positive constant times 2ℓ+1 on infinitely many degrees. This is impossible. The argument projects a single fixed degree before using its outgoing asymptotic and then applies Parseval, so it does not exchange an infinite angular sum with a far-radius limit. Other azimuthal modes only increase the norm.

The exact high-multiplicity algebra script was inspected, copied to the reviewer-owned directory because it writes an output file, and executed there. All rational assertions passed; `R4_EXACT_REPLAY.log` preserves the output. This validates the displayed algebra, not the PDE induction by computation. The seed has at least eight independent shell eigenfunctions; neither the proof nor this review asserts that those exhaust E.

## Full-norm analyticity and curve-selection gate

The final proof establishes Δ:P→L²(S²;C) real analytic in Banach norm on an open finite-dimensional real parameter domain. Its graph extension depends analytically on the finite parameters; Jacobian and inverse metric coefficients are analytic in bounded coefficient norm. This gives an analytic variational operator X_j→X_j*. At the actual reference exterior its shifted form is coercive and its mass perturbation compact; exact outgoing Dirichlet uniqueness removes the kernel, so the inverse exists. The spherical DtN real-part estimate from the complete C087 foundations is consistent with this Gårding step. A local inverse Neumann series then gives real-analytic H¹ solution dependence. On a fixed containing sphere the coordinate map is the identity; trace, fixed DtN and full angular Green representation are bounded linear operations. Consequently the far-field map is genuinely analytic into the entire L² response. No unknown interior or shell resolvent is inverted.

It follows that J=||Δ||² is real analytic. Treat the complex Hilbert space as real: the norm square is a continuous real quadratic polynomial. Equivalently the normally convergent Hilbert-valued power series can be squared by the continuous inner product, giving an absolutely convergent real scalar series. This preserves the complete far-field equality because J=0 iff Δ=0 in L², and the physical far fields are smooth. It introduces no finite angular moments.

For real ε the set {J=0,ε>0} is semianalytic. For complex ε use {J=0,|ε|²>0} in the real parameter coordinates. An endpoint-analytic selected arc through the seed has ε(t) a nonzero convergent scalar power series, so its first nonzero derivative occurs at a finite order. If the geometry family supplies C^N parameter curves in C∞ for every finite N, composition with this arc satisfies the frozen all-N theorem and produces the desired contradiction. Analyticity merely on t>0 would not suffice.

## Primary-source audit actually read

Jesús M. Ruiz, *Basic Properties of Real Analytic and Semianalytic Germs* (1986), paper_id `PSMIR_1986___4_29_0`, theorem_id `Curve Selection (7.2)`, no arXiv id. Complete imported statement: for an open Ω⊂R^n, a semianalytic Z⊂Ω, and 0∈Ω∩closure(Z), there exist η>0 and an analytic c:[0,η)→R^n with c(0)=0 and c(t)∈Z for every 0<t<η; the interval may be shrunk so the image stays in Ω. The definitions and complete printed proof were read from the downloaded primary PDF's extracted text, including the coordinate homomorphism into R{t}. Thus endpoint analyticity is explicit. The classical proof invokes its algebraic specialization/local-parametrization foundations; the reviewer does not claim a new proof of those foundations. The frozen R6 dependency is hash `6e2e3e694dac77fe103c07bf1687022613a1d32d2012072f4d69bfdeafbe62ed`.

Dalla Riva–Luzzini–Musolino, arXiv `2110.05393v2`, theorem_id `Theorem 4.5`: for a bounded connected C^(1,α) reference domain Ω⊂R³ with connected complement, 0<α<1, an injective C^(1,α) boundary map with injective differential, k∈C with Im k≥0, and boundary datum g∈C^(1,α)(∂Ω), the outgoing exterior Dirichlet solution's entire far field is given by a real-analytic map into C²(S²). Analyticity at real k means local real-analytic continuation from the closed half-plane. This full statement's definitions, Theorem 2.3 invertibility proof, Propositions 3.2–3.4, and Theorem 4.5 proof were read from R6's downloaded/extracted primary source. For this application reference Ω is separately each ball and g_j=−(αI0+εp_d)∘φ_j. Their e^(ikr)/r far-field convention differs from C087 by the constant 4π. Analyticity and the exact zero set are unchanged.

The source theorem alone has only C^(1,α) shape regularity. The frozen corollary separately assumes the needed stronger property: Q⊂R^M is one common open neighborhood and each real graph map is analytic into C^m(S²) for every nonnegative integer m, with C∞ values. Composition with the selected analytic finite-dimensional arc is therefore C^N in every C^m for every finite N. Consistency of these derivatives gives precisely a C^N curve in the C∞ topology used by the all-N statement. Continuity in C^0 permits shrinking Q to preserve positive radii and a positive radial gap, so the complete obstacles remain distinct, nested, smooth and have connected exteriors throughout the selected arc.

The final contradiction uses no assumed path: if the asserted static neighborhood failed, exact points with ε≠0 would approach the seed. Semianalytic curve selection provides a new endpoint-analytic arc of such exact points. Its nonzero complex ε germ has a finite first activation order. All other all-N hypotheses hold on the composed physical family, so the already reviewed theorem rules out that arc. Therefore the seed is not in the closure of the exact nonzero-ε locus, which is exactly the asserted neighborhood conclusion. The selected arc is an analytical consequence of finite-dimensional analyticity; it is not a claim that every original ambiguity has a deformable realization.

## Scope boundaries

The seed's incident field is auxiliary radial I0. A local static exclusion inside one specified finite-dimensional analytic family is not the original arbitrary-obstacle uniqueness statement. The neighborhood can depend on the family. No Banach-dimensional curve-selection theorem, no arbitrary C∞ flat activation exclusion, no global path-connectivity reduction, and no uniform neighborhood over all smooth shapes follows.

The frozen R4 theorem fixes its special high-multiplicity seed. A general mπ radial seed extension must explicitly replace the numerical degree cutoff by ℓ(ℓ+1)>k²b² and retain the real factor (-1)^m in the outer-wall normal. The same induction supports those replacements, but they should appear in any broadened final statement.

## First open original arrow

No unsupported line is identified within the two frozen selected statements. The first open original arrow is an incidence-specific static restriction for arbitrary unchanged admissible smooth obstacle pairs without a finite-dimensional analytic-family or auxiliary-seed hypothesis, or an exact admissible original-plane counterpair. The present review does not close that arrow.
