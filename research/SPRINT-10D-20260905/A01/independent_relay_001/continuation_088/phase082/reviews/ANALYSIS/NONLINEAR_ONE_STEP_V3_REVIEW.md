# C088 ANALYSIS independent review: actual nonlinear one-step contraction

Terminal verdict: CHECKPOINT.

## Exact input and conclusion

Final frozen input: `phase_082/tasks/R1/ACTUAL_ONE_STEP_CONTRACTION_PROOF_V3.md`, SHA256 `5a2f93fb9db582d1436a48bbc685299489da6a462c7f681dc4a43919aa9d32b3`. The full V2 proof at hash `6389487ffdfca2551a904e10e81d0d64083a0a88c4cd69c1f76186e116be42c3` was read. A whole-file byte comparison verified that V3 changes only the version note and the complete section 7 paragraph quoted and checked below; every other proof byte is identical. This binds the complete review to V3, not to an assumed unchanged statement.

The nonlinear-field and rate-barrier dependency is specifically `phase_082/tasks/R1/NONLINEAR_RATE_BARRIER_PROOF_V2.md`, SHA256 `39ac33a6b4ca4ae8b407d7ccf260a464db2d6711564cbf0871e5913b8a593cff`, independently reviewed in NONLINEAR_RATE_V2_REVIEW.md. Earlier versions are not silently accepted. No unsupported analysis implication was found in the final selected one-step statement and its now-qualified discussion. No external verifier or formalization was used.

The statement constructs actual smooth real finite-harmonic graph pairs near the fixed auxiliary radial seed under the full incident mixture I_epsilon=(1-epsilon)I0+epsilon p_d. For every tau>0 their fixed C^(m,alpha) size is at most C_tau |epsilon|^(3/4-tau), and their complete actual far-field residual is at most C_tau |epsilon|^(3/2-tau). The same explicit cutoff construction works for all tau, with constants and smallness thresholds allowed to depend on tau. The residual contracts relative to the reference pair and remains strictly nonzero. It is neither an exact counterpair nor an iteration theorem.

## Actual real control and retained resonance

The incident derivative is exactly p_d-I0. In the unnormalized Legendre basis its coefficient is alpha_l=(2l+1)i^l-M 1_{l=0}. Set C_l=exp(iA)alpha_l. The chosen common outgoing coefficient t_l=-i exp(-iA) Im C_l obeys

    exp(iA)(alpha_l j_l+t_l H_l)=Re C_l j_l+Im C_l y_l.

This expression is real for real radius and its endpoint values equal -exp(iA)q_j times the author's real graph-velocity coefficient. The physical derivative is a total derivative with incident p_d-I0 and outgoing remainder; it is not claimed that this total derivative itself radiates. Exterior Dirichlet uniqueness on each ball identifies the stated physical solution. Thus the complete derivative far-field difference vanishes in every retained degree.

No inverse at a shell resonance is used. The same explicit common-field choice is legal at every resonant degree and is one allowed choice of the free resonant parameters. The incident plane is never truncated: only the graph velocity is finite, and all higher incident coefficients and their physical scattered responses remain in the residual.

## Uniform control in the actual graph norm

The Legendre coefficient absolute-sum recurrence S_(l+1)<=2S_l+S_(l-1), S0=S1=1, gives S_l<=3^l. An rth derivative coefficient sum is at most l^r3^l. The finite smooth sphere atlas and the chain rule therefore give the stated C^(m+1) bound by C_m3^l(1+l)^(m+1); on the compact sphere this controls C^(m,alpha). Combining with the exact fixed-radius Hankel upper bound and |alpha_l|<=C(1+l), then summing l<=N, gives C K^N(1+N)^pD_N in the genuine real graph norm. The constants are fixed independently of N and epsilon.

This is the norm needed for the common-radius Banach Taylor estimate. It does not replace the shape norm by a weaker modal L² norm. Every individual graph is a finite sum, hence smooth, even though its degree tends to infinity as epsilon tends to zero.

## All omitted modes and exact factorial balance

For l>N the actual graph-velocity coefficient is zero. The plane-response outgoing coefficient is -(2l+1)i^l j_l(z)/H_l(z). Using the proved bounds |j_l(z)|<=z^l/((2l+1)D_l) and |H_l(z)|>=D_l/z^(l+1) yields exactly z^(2l+1)/D_l². Thus the difference of the two actual responses is bounded by C K0^l/D_l².

The far-field multiplier has modulus 4pi/k and ||P_l||²=4pi/(2l+1). Parseval retains the entire tail sum K0^(2l)/((2l+1)D_l^4). The next-term ratio is

    K0² (2l+1)/((2l+3)(2l+1)^4) <= K0²/(2l+1)^4.

It is eventually at most one half, so the complete tail is bounded by its first term times a fixed constant. This proves the stated L² upper bound C K1^N/D_N² after harmless fixed constants are enlarged. There is no omitted large-degree approximation error or projection of the nonlinear remainder.

For eta=|epsilon|, the largest integer N with D_N<=eta^(-1/4) satisfies eta^(-1/4)/(2N+1)<D_N<=eta^(-1/4). The selected N tends to infinity and D_N>=N! implies N=o(log(1/eta)). Hence every fixed K^N times a polynomial in N is eta^(-o(1)). Setting f=epsilon h^N gives delta<=eta^(3/4-o(1)), and the retained-derivative error is bounded by eta K1^N/D_N²<=eta^(3/2-o(1)).

## Actual nonlinear estimate and strict nonzero contraction

The separately reviewed fixed-domain analytic map and material-to-Eulerian bridge apply uniformly to these actual smooth graphs. Consequently the exact full physical far-field difference, not a simulated residual or only its derivative, is bounded by the sum of the complete derivative tail, C delta² and C eta delta. These are respectively eta^(3/2-o(1)), eta^(3/2-o(1)) and eta^(7/4-o(1)). For each tau>0 they imply the announced 3/2-tau rate.

The graph norm tends to zero. The displayed positive-radius and radial-gap inequalities then ensure bounded, distinct, nested complete smooth obstacles with connected exteriors for every sufficiently small nonzero epsilon. No limit obstacle substitutes for these finite graphs.

At the undeformed pair the residual is exactly epsilon P by incident linearity. P is nonzero because the verified positive high-degree determinant forces different j_l/H_l values at the two radii and the true plane coefficient is nonzero. Hence the reference norm is eta||P|| with a fixed positive factor. Taking tau<1/2 proves that the constructed residual/reference ratio tends to zero.

To show the actual residual is nevertheless nonzero, take tau=1/24 in the graph bound. Then delta<=C eta^(17/24), and 17/24>2/3. All hypotheses of the precisely bound rate theorem apply to these smooth graphs. An exact zero residual for arbitrarily small epsilon would violate that theorem; its quantified epsilon0 in fact excludes every sufficiently small zero. No positive numerical residual is being used as evidence of nonvanishing.

## Version-specific scope repair

In V2 section 7, the explanatory claim about a hypothetical iteration converging in C^(m,alpha) did not specify a smooth limiting pair. C^(m,alpha) convergence of smooth graphs alone does not preserve C-infinity regularity, while the invoked rate theorem is stated for smooth graphs. This was a scope omission in that discussion, not a failure of the actual finite-step theorem. The reviewer reported it before V3 and did not alter the author file.

V3 explicitly requires an admissible C-infinity limiting pair, notes the regularity issue, and uses continuity of the actual far-field map in the fixed chart to identify its limiting residual. With a uniform small graph-size bound as epsilon tends to zero, this is the precise condition under which the stated rate theorem rules out that hypothetical limit. The final proof does not claim that such an iteration exists, that nonspherical derivatives have the reference diagonal form, or that an arbitrary later residual is the same special plane target.

## Dependencies, reproducibility and first open arrow

The proof uses only the fully bound nonlinear rate packet's exterior analyticity, physical derivative, exact Hankel/Rodrigues estimates, and the explicitly proved Legendre and factorial estimates. The primary shape-derivative theorem and its complete source proof were independently read as recorded in NONLINEAR_RATE_V2_REVIEW.md. Exact finite Gaussian-integer checks of the Hankel identity are in nonlinear_rate_exact_checks.py and NONLINEAR_RATE_EXACT_CHECKS.log; the infinite tail estimates above are proved analytically and do not rely on those finite checks.

Reproduce the construction directly from author formulas (2.1) and (5.1)-(5.2); apply the complete tail bound and fixed-neighborhood Taylor estimate. No floating-point solver or existence assumption is needed. The incidence is still the mixture with small epsilon, not the original pure plane at epsilon=1.

No unsupported line remains within the final selected theorem. The first open route arrow is a controlled sequence of corrections of the actual nonspherical geometries and their new residuals that converges to full equality while escaping the excluded rate regime. Even such a result would still require an admissible continuation to the original pure-plane endpoint. The original arbitrary-smooth-obstacle problem remains UNRESOLVED.
