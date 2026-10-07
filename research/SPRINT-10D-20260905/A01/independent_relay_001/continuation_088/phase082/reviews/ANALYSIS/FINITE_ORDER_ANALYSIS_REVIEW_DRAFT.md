# C088 independent ANALYSIS review: finite-order activation and static analytic closure

This draft records the completed analysis of the frozen all-N proof and primary dependencies. A final bound review of the static corollary awaits its complete frozen statement. No original-target promotion or external verifier acceptance is claimed.

## Frozen all-N input

`tasks/R4/FINITE_ORDER_RETURN_PROOF.md`, SHA256 `2fc2a70f68a588536653e6de0ba81d90712f5a7ad7541e930aa6b423446adcf3`.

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

If Δ:P→L²(S²;C) is real analytic in Banach norm on an open finite-dimensional real parameter domain, J=||Δ||² is real analytic. Treat the complex Hilbert space as real: the norm square is a continuous real quadratic polynomial. Equivalently the normally convergent Hilbert-valued power series can be squared by the continuous inner product, giving an absolutely convergent real scalar series. This preserves the complete far-field equality because J=0 iff Δ=0 in L², and the physical far fields are smooth. It introduces no finite angular moments.

For real ε the set {J=0,ε>0} is semianalytic. For complex ε use {J=0,|ε|²>0} in the real parameter coordinates. An endpoint-analytic selected arc through the seed has ε(t) a nonzero convergent scalar power series, so its first nonzero derivative occurs at a finite order. If the geometry family supplies C^N parameter curves in C∞ for every finite N, composition with this arc satisfies the frozen all-N theorem and produces the desired contradiction. Analyticity merely on t>0 would not suffice.

## Primary-source audit actually read

Jesús M. Ruiz, *Basic Properties of Real Analytic and Semianalytic Germs* (1986), paper_id `PSMIR_1986___4_29_0`, theorem_id `Curve Selection (7.2)`, no arXiv id. Complete imported statement: for an open Ω⊂R^n, a semianalytic Z⊂Ω, and 0∈Ω∩closure(Z), there exist η>0 and an analytic c:[0,η)→R^n with c(0)=0 and c(t)∈Z for every 0<t<η; the interval may be shrunk so the image stays in Ω. The definitions and complete printed proof were read from the downloaded primary PDF's extracted text, including the coordinate homomorphism into R{t}. Thus endpoint analyticity is explicit. The classical proof invokes its algebraic specialization/local-parametrization foundations; the reviewer does not claim a new proof of those foundations. The frozen R6 dependency is hash `6e2e3e694dac77fe103c07bf1687022613a1d32d2012072f4d69bfdeafbe62ed`.

Dalla Riva–Luzzini–Musolino, arXiv `2110.05393v2`, theorem_id `Theorem 4.5`: for a bounded connected C^(1,α) reference domain Ω⊂R³ with connected complement, 0<α<1, an injective C^(1,α) boundary map with injective differential, k∈C with Im k≥0, and boundary datum g∈C^(1,α)(∂Ω), the outgoing exterior Dirichlet solution's entire far field is given by a real-analytic map into C²(S²). Analyticity at real k means local real-analytic continuation from the closed half-plane. This full statement's definitions, Theorem 2.3 invertibility proof, Propositions 3.2–3.4, and Theorem 4.5 proof were read from R6's downloaded/extracted primary source. For this application reference Ω is separately each ball and g_j=−(αI0+εp_d)∘φ_j. Their e^(ikr)/r far-field convention differs from C087 by the constant 4π. Analyticity and the exact zero set are unchanged.

The source theorem alone has only C^(1,α) shape regularity. The final corollary must separately assume a finite-dimensional family analytic in a function-space topology that supplies every spatially smooth graph jet required by the all-N theorem. A suitable explicit requirement is real analyticity into C^m(S²) for every m on the same parameter neighborhood, with real C∞ graph values.

## Scope boundaries

The seed's incident field is auxiliary radial I0. A local static exclusion inside one specified finite-dimensional analytic family is not the original arbitrary-obstacle uniqueness statement. The neighborhood can depend on the family. No Banach-dimensional curve-selection theorem, no arbitrary C∞ flat activation exclusion, no global path-connectivity reduction, and no uniform neighborhood over all smooth shapes follows.

The frozen R4 theorem fixes its special high-multiplicity seed. A general mπ radial seed extension must explicitly replace the numerical degree cutoff by ℓ(ℓ+1)>k²b² and retain the real factor (-1)^m in the outer-wall normal. The same induction supports those replacements, but they should appear in any broadened final statement.
