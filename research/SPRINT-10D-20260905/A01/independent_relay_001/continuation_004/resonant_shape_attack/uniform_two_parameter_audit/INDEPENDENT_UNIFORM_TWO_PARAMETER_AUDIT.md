# Independent audit of the uniform two-parameter candidate

Date: 2026-09-09. Independent mathematical audit, with no native request.
Reviewed root candidate: ../UNIFORM_TWO_PARAMETER_CANDIDATE.md.
The root candidate was read only. This audit examines the new large-detuning proof and the uniform h, rho, epsilon_0 quantifier, including the actual radial-segment conclusions of the cited inputs. It does not use any PASS label as a mathematical premise.

## Disposition

**No mathematical defect was found in the new proof or its uniform quantifier.** Subject to supplying and checking the full listed synchronous-screen, phase-classification, bounded-dark, unbounded-dark, critical-bright, and physical-thickening proofs, the candidate establishes the stated two-parameter neighborhood for this two-equal-window family.

In particular, the large-detuning calculation treats the full three-vector effective equation and both signs of the detuning. The final compactness argument legitimately upgrades the sequential regime statements to one common positive width and one product neighborhood. It does not require the separate regimes to arrive with a previously uniform width.

The original unrestricted obstacle-uniqueness problem remains unresolved. No claim about arbitrary window geometries, moving outer walls, or closed components outside the concentric sandwich is supplied by this result.

## 1. Large detuning: exact full-vector inversion

Let delta_j=R_j-R_* with R_j -> R_*, epsilon_j ->0, and |delta_j|/epsilon_j^3 -> infinity. The simple-zero expansion gives sigma_j/delta_j ->1, so sigma_j is nonzero eventually and |sigma_j|/epsilon_j^3 -> infinity.

Uniform pole-removed aperture estimates imply M_j=O(epsilon_j^3) and b_j=O(epsilon_j^3). Therefore ||M_j/sigma_j|| ->0, and for large j

    t_j = sigma_j^-1 (I+M_j/sigma_j)^-1 b_j,
    |t_j| <= C epsilon_j^3/|sigma_j| ->0,
    (sigma_j/epsilon_j^3)t_j -> kappa Vg.

These are operator-norm statements for the full three-dimensional matrix. Neither its rank-two leading moment matrix nor the normal direction causes a problem, because it is I+M_j/sigma_j that is inverted. No estimate for a singular leading M_j is being used in this regime.

The load g_(R_j)-E_(R_j)t_j converges to g_* in every fixed smooth norm. The uniform bound ||S f||_1 <= C epsilon^3 ||f||_infinity supplies bounded total variation of h_j dS/epsilon_j^3. Its limit is the stated nonzero complex atomic distribution

    mu = kappa(g_1 delta_(omega_1)+g_2 delta_(omega_2)).

The fixed source directions remain distinct. The pole-removed interior kernel is jointly smooth in R and the observation/source variables on each fixed compact ball inside B_(R_*). Consequently the asserted convergence of W_j=P_R^reg h_j/epsilon_j^3 in every fixed inner C^m norm follows from the moment convergence and these kernel bounds. The R_*^-2 factor at the inner sphere is consistent with physical-area source normalization and a unit-sphere multiplier.

## 2. The large-detuning phase test has all its hypotheses

The proposed angular rescaling is real:

    Y_j=(sigma_j/epsilon_j^3) E_(R_j)t_j/[k j_1'(kR_j)].

It has the finite limit kappa E_*Vg/[k j_1'(beta)]. The real and imaginary parts of g are independent vectors in R^2 precisely because Im(conjugate(g_1)g_2) !=0. The real injective map V preserves that independence, and multiplication by the real nonzero scalar does not change it. Thus Y_0 has independent real and imaginary degree-one coefficient vectors.

Evaluation at the source directions gives the claimed common-factor multiples of

    g_1+q g_2,   q g_1+g_2.

Neither can vanish. For q !=0, such vanishing would make g_1 and g_2 real-proportional. For q=0, it would make one of them zero. Both alternatives contradict the assumed imaginary cross product. Therefore every active atom of mu lies away from the zeros of Y_0, and mu is nonzero. The complete finite-jet phase classification applies directly; its polar exceptions cannot occur at this support.

Choose one direction where the limiting residual is nonzero. Convergence of Y_j and C^1 convergence of W_j provide a positive fixed radial half-width along the selected sequence, with the residual bounded away from zero. The crucial identity is exact:

    U_j = j_1(kr)(epsilon_j^3/sigma_j)Y_j + epsilon_j^3 W_j,
    epsilon_j^-3 Im(conjugate(Y_j) U_j)
        = Im(conjugate(Y_j) W_j).

Both j_1(kr) and epsilon_j^3/sigma_j are real. Hence there is no amplified angular-coefficient error to estimate, even when the resonant contribution is much larger than the regular contribution. This proves the radial nonzero segment for either sign of delta. No finer expansion of delta or of t is required.

## 3. The sequential regime exhaustion is complete

Every sequence of ratios (R_j-R_*)/epsilon_j^3 has a subsequence convergent in the compact extended real line. Its possible limits are exhausted by:

1. Infinite modulus: the new proof in section 3.
2. A finite value outside zero and the two bright shifts: the full noncritical synchronous proof.
3. Either negative bright shift: the full critical-bright proof, including the coincident-shift case q=0.
4. Zero: the dark amplitude alternatives.

In the last case, reflection gives an exactly zero off-block coupling between P and n. The planar matrix divided by epsilon_j^3 tends to the positive definite restriction of kappa VV^T to P, so its exact inverse is bounded and t_P converges with V^T t_P ->g. This conclusion is independent of the size of the normal amplitude.

A sequence of complex scalar normal amplitudes has either a bounded subsequence or a subsequence with modulus tending to infinity. Together with bounded t_P, these are exactly the amplitude assumptions of the bounded-dark and unbounded-dark inputs. Oscillations require further subsequence extraction, which the argument explicitly allows; no dichotomy for the entire original sequence is asserted.

The full bounded-dark proof was checked again at its sections 6–7. It explicitly gives a uniform positive phase residual on a fixed radial interval, followed by the exact identity implying U !=0 on that entire interval. Its use here is therefore supported even though its displayed main theorem emphasizes exclusion of Omega.

The corresponding complete proofs are sequential arguments: uniform coercivity, matrix limits, finite-dimensional or finite-jet compactness, and fixed compact kernel convergence remain valid after restricting to an arbitrary discrete epsilon sequence. No proof step requires the detuning family to be continuous in epsilon or to be defined with a regular interpolation between the selected values. Thus their use along the selected subsequences is legitimate.

For the new unbounded-dark input, its actual proof includes the epsilon^10 positive radiation coefficient, uniform smooth radiative load bound, zero-preserving real-linear transformation, first-moment support dichotomy, and the phase residual on a fixed radial interval. The synthesis invokes this stronger radial statement, rather than inferring one from a bare domain-exclusion label.

## 4. Why one product neighborhood follows

A useful formalization of the last step is the following elementary lemma.

Let G(x,h) be a property of a parameter x and positive width h, and suppose G(x,h) implies G(x,h') whenever 0<h'<=h. If every sequence x_j approaching a boundary point x_* has a subsequence on which G(x_j,h_*) holds eventually for some fixed h_*>0, then there exist a neighborhood N of x_* and h>0 such that G(x,h) holds for every admissible x in N.

Indeed, if no such neighborhood and width existed, choose x_j at distance less than 1/j with G(x_j,h_j) false for a prescribed positive h_j ->0. The assumed good subsequence has a fixed width h_*>0. For large selected j one has h_j<h_*, so monotonicity forces G(x_j,h_j), a contradiction.

Here x=(R,epsilon), the boundary point is (R_*,0), and G(x,h) means that some direction has no zero anywhere on its closed radial segment of half-width h. G is monotone under decreasing h: one simply takes a subsegment in the same direction. It does not require that direction to be independent of x.

The candidate implements precisely this lemma. Negation of the proposed triple supplies, for each shrinking h_j,rho_j,epsilon_j^max, a pair (R_j,epsilon_j) such that every direction has at least one zero on its h_j segment. The choices rho_j<=1/j and epsilon_j^max<=1/j force simultaneous convergence to (R_*,0). Section 4 then supplies a good subsequence with a positive width h' fixed along that subsequence. Eventually h_j<h', contradicting the bad-pair property.

This argument is stronger than pointwise convergence along one path and does yield all pairs in a product neighborhood. It is not necessary to treat sequences converging to each separate fixed R!=R_*: if no product neighborhood about R_* worked, the displayed shrinking-neighborhood counterexample would already converge to R_* and contradict the sequential assertion.

The initial geometric restrictions are compatible with the negation argument. Taking h_bar<(R_*-r_*)/4 and rho_j<=(R_*-r_*)/4 ensures r_*+h_j<R_*-rho_j. Taking h_bar<r_*/2 ensures a positive inner radius. Finally, decreasing any obtained h, rho, or epsilon_0 preserves the property. These decreases impose the desired strict inequalities, the isolated-pole interval, and disjointness of the windows uniformly for R in the final neighborhood.

## 5. Domain and physical-thickening consequences

The condition r_*+h<R_*-rho ensures that the whole tested segment lies strictly inside the actual sphere for every admitted R. It is therefore in the screen complement where the field is smooth. An open domain containing B_(r_*-h) and with compact closure inside B_(r_*+h) has a first exit on the selected ray. This exit belongs to its topological boundary and lies between the two radial bounds, contradicting the stipulated zero trace. Neither connectedness nor boundary smoothness of the proposed domain is needed for this first-exit argument.

For each fixed parameter pair the continuous physical field has a strictly positive minimum of its modulus on the compact segment. The full fixed-screen thickening convergence theorem can preserve this by choosing the thickness after R and epsilon are fixed. This proves the stated pointwise-in-parameters physical consequence; it supplies no uniform thickness scale, and the candidate does not claim one.

## Final assessment

The missing large-detuning case is supplied by the new full-vector inversion and exact real phase rescaling. The listed finite-ratio and amplitude alternatives exhaust all remaining simultaneous sequences. The monotonicity of the radial nonzero property then makes the diagonal contradiction sufficient for one uniform triple (h,rho,epsilon_0).

No repair is demanded by this audit. Acceptance remains conditional on assembling and checking all full dependency proofs with the candidate. This is a small theorem about one specified two-window construction near one isolated radial pole; the original unrestricted uniqueness objective remains open.

Reviewed primary-source SHA-256: 8879098733274F162D5DEDF62ECD5CEC7E09330175E6AB13F900C738F37C8F9C
