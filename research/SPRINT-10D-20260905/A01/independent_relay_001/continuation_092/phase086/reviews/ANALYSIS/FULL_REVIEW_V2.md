# C092 independent analysis/geometry full-chain review — frozen V2

Terminal verdict: **CHECKPOINT**.

Review finding: **No critical mathematical error or proof gap identified in the exact scoped V2 statement and proof.** This is a nonauthor review, not verifier-service acceptance. The original problem remains UNRESOLVED; no complete stationary pair is constructed; NOT_FORMALIZED.

## 1. Exact binding and independence

The same NONAUTHOR_ANALYSIS_GEOMETRY context reviewed the complete new V2 main proof and statement. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES; requested gpt-6-astra/ultra; effective backend UNKNOWN. V1 reports remain unchanged. No author repair was originated, no other reviewer draft was read, and no service, configuration, Git, Goal, installation, numerical-scattering, descendant, or model-session action was taken.

| Frozen input | Actual SHA256 |
|---|---|
| STATEMENT_V2.md | `dca54b50e5fbf03c8da1f3707875001b48429d533744824fe7c00a2b0d7d7b51` |
| PROOF_V2.md | `6099caac5ed60b778314de8fa44b4374c4f5e4286256df06c62202d083b0da09` |
| Complete appended C090 proof | `558c36a711140730d7dfc07f5ffd36b13c487f0497ab969e9abcd9727418d4db` |

Both V2 hashes match BINDING_V2.json. Actual byte comparison establishes that the C090 suffix is byte-identical in V1, V2, and the staged C090 original, including its full raw text. Only after that check was the already completed direct reading/reconstruction of this unchanged dependency reused. The V2 conclusion was then reconstructed independently; a V1 audit verdict is not its premise. The complete foundation audit remains available in FULL_REVIEW.md Section 3.

## 2. Statement and complete dependency chain

The theorem now fixes two arbitrary nonempty admissible seeds D₁,D₂, with their actual original-plane far fields f₁,f₂, and explicitly assumes c₀=Re(f₁(d)conjugate(f₂(d)))>0. It studies (D₁,D₂+td) for sufficiently large positive t. Constants may depend on both fixed seeds,k,d and on this positive overlap. This is a genuine extension beyond congruent seeds, but not an arbitrary-pair theorem.

The appended C090 proof supplies complete own-exterior existence/uniqueness, smooth finite graph dependence, the full bilinear reciprocal kernel, and the correctly transported Euler derivatives. Its all-mode outgoing spherical operator has strictly positive imaginary multipliers, so its Fredholm inverse has no hidden interior nonresonance assumption. Compactly supported ambient diffeomorphisms preserve all components and connected exteriors. The full local regularity and coefficient/inverse differentiation justify both current-chart shape derivatives and outer-sphere trace continuity. The boundary-normal orientation, complete-area factors, and tangent/acceleration terms remain unchanged. The stronger critical H^{1/2} remainder bound is not used to create a sign.

The new chain is:

    own-exterior translation covariance
    → exact complex full-response correlation
    → smooth complex latitude averages and both pole derivatives
    → exact integration identities with both lower endpoint terms
    → signed curvature using the explicitly positive forward overlap
    → full stationary normal-graph Hessian via the acceleration chain rule.

The nonempty noncongruent seed claim separately uses optical forward nonvanishing, fixed-sphere pointwise continuity, and positive volume variation. Positive residual at large t separately uses decay of the complete complex correlation; it does not require different-seed inverse uniqueness.

## 3. Exact translation, complex correlation, and optical normalization

The translated second total field exp(ikd·a)U₂(x-a) has exactly the coefficient-one original incident plane and is used only on its own translated exterior. Outgoing uniqueness gives f₂,a(θ)=exp(ik(d-θ)·a)f₂(θ). Therefore, with g=f₁conjugate(f₂) and B=(N₁+N₂)/2,

    E(a)=B-Re∫g(θ)exp(-ik(d-θ)·a)dθ.

This sign of the exponential is correct for the first-linear inner product convention. The complex density g cannot be replaced by Re g before integration. Direct differentiation yields the displayed E_d=Re(ik∫ug exp(-iktu)) and E_ee=Re(k²∫(θ·e)²g exp(-iktu)). Their signs are correct.

For each nonempty seed, zero far field contradicts the nonzero boundary trace -p after complete outgoing uniqueness. Green's representation and the material-outward normal give f_j(d)=∫conjugate(s_j)∂_νs_j. The full flux limit is kN_j/(16π²), hence Im f_j(d)>0. This proves nonzero forward values. It does not establish an acute product for unrelated seeds, and V2 does not use it that way.

The phrase that (F) is a restriction is read as an additional retained hypothesis. The packet does not construct actual seeds with nonpositive overlap, and no such construction is needed for this conditional theorem. An abstract pair of upper-half-plane complex numbers alone would not be a physical counterexample to any claim.

## 4. Complex endpoint smoothness and all constants

The latitude argument applies separately to the real and imaginary parts of smooth g. Near each pole the averaged functions of transverse radius are smooth even functions. The Taylor expansion with differentiated remainder gives smooth dependence on radius squared, and radius squared=u(2-u) gives smooth u dependence at both ends. The quadratic angular weight is even and does not require seed or far-field symmetry. Dependence on a transverse unit e is a quadratic combination of three fixed smooth weighted averages, which gives all needed uniform norms.

Consequently W₀=2πf₁(d)conjugate(f₂(d)), W₂=2πf₁(-d)conjugate(f₂(-d)), and V'_e(0)=W₀, V'_e(2)=-W₂. These are complex identities. Only b₀=Re W₀=2πc₀ is asserted positive. No assumption is made about W₂, and no division by it occurs.

## 5. Independent recomputation of both complex integration identities

Write I(P)=∫₀²P(u)exp(-iKu)du, K=kt, z=exp(-2iK), and [P]=P(2)z-P(0). The exact recurrence is

    I(P)=(i/K)[P]-(i/K)I(P').

For A=uW, multiplying its two-step expansion by ik gives

    E_d=-(2/t)Re(W₂z)
          +(1/(kt²))Re{i([A']-I(A''))}.

The lower term -iA'(0)/(kt²) is present. Since A'(0)=W₀ is generally complex, its real part need not vanish. The C₁ bound correctly includes |A'(0)|.

For V_e with zero endpoint values, its three-step expansion is

    E_ee=-(1/t²)Re(W₂z+W₀)
           +(1/(kt³))Re{-i([V''_e]-I(V'''_e))}.

The lower term iV''_e(0)/(kt³) is present and C₂ correctly includes |V''_e(0)|. Both signs follow from the recurrence above. Eliminating Re(W₂z) gives exactly

    E_ee-E_d/(2t)=-b₀/t²+r₂-r₁/(2t).

The displayed C=C₁/2+C₂ therefore bounds the absolute error by C/t³, uniformly in every transverse unit e. The threshold T>2C/b₀ yields E_ee≤-πc₀/t² whenever E_d=0. It is acceptable that this threshold deteriorates as the fixed positive overlap becomes small.

`EXACT_COMPLEX_V2_CHECK.py` independently checks these identities in Q(i), using its own exact definite-antiderivative recurrence. It tested 315 complex polynomial pairs with three complete identities per pair. It also explicitly checks that both lower endpoint terms have nonzero real contribution for a purely imaginary constant W; omitting either is detected. All checks passed. These are algebra tests, not arbitrary-complex-density physical realizations or numerical scattering evidence.

## 6. Large-t nonzero residual and geometric separation

One integration by parts gives |I(W)|≤C₃/t. Both N_j are positive, so taking T>4C₃/(N₁+N₂) yields E(td)≥(N₁+N₂)/4>0. The factor four is correct. This argument remains valid even if the unshifted seeds hypothetically have equal data. Thus there is no hidden use of the original conjecture or of a special-seed uniqueness result.

The support extrema M₁ and m₂ exist on the nonempty compact seed closures. Taking t>M₁-m₂+1 makes every translated-second point lie beyond every first point in the d-projection, with positive gap. Cauchy–Schwarz then gives positive Euclidean distance. Each obstacle remains bounded and original-admissible for each chosen finite t. The family need not have a common bounded container, and none is claimed.

## 7. Actual adjoint and complete shape-Hessian transfer

The residual-generated superposition of the complete testing total fields produces the exact I_R incident component and outgoing difference on each own exterior. The conjugate of R appears in the density, the reciprocal kernel is bilinear, and the first-linear Hilbert convention yields

    DE[h₁,h₂]=-∫h₁Re(q₁ζ₁)+∫h₂Re(q₂ζ₂).

All walls and q/ζ zeros are included without division. Whole-wall stationarity therefore gives zero axial translation derivative, permitting use of the curvature bound.

The whole translated second boundary admits a smooth current-normal graph g_s, with g'_0=e·ν₂ and generally nonzero g''_0. The graph-path chain rule retains DE[(0,g''_0)] and removes it only after full stationarity. It follows that the complete graph Hessian on (0,e·ν₂) equals the exact translation curvature. Its positive first-response square, full residual second response, and all own-exterior interactions have already been differentiated in the exact correlation formula. There is no omitted positive cost or dropped cross term.

Smooth finite-parameter dependence and the negative Hessian give descent for both small nonzero signs in each fixed real smooth graph direction. Ambient diffeomorphisms and sufficiently small displacement preserve own topology, connectedness, and the established positive distance. Translation-local minima are separately ruled out by finite-dimensional stationarity plus the negative curvature. This does not convert a translation critical point into a whole-wall critical point.

## 8. Noncongruent physical seed class

For any fixed admitted D, the complete outward constant normal graph D_ε is realized by the same actual tubular ambient diffeomorphism, for sufficiently small positive ε. It retains every component and the connected exterior. The derivative of its volume is ∫_Γ1 dS>0, obtained from the Jacobian derivative and divergence theorem. Therefore its volume differs from D for every sufficiently small positive ε. Euclidean isometries preserve volume, so these seeds are noncongruent. No convexity or symmetry is used.

The pointwise far-field continuity proof is essential and valid. On a fixed sphere enclosing all these small graphs, the pulled-back inverse gives continuous H^{1/2} scattered trace b_ε. The fixed complete outgoing sphere operator T maps it continuously to H^{-1/2}. For a fixed observation direction, the representation

    f_ε(θ)=∫_Σ[b_ε∂_rP_θ-P_θTb_ε]

is a continuous scalar Sobolev-duality functional because both plane traces are smooth. Thus f_ε(d)→f_D(d). This does not use unbounded point evaluation on L²(S²). Optical nonvanishing then yields Re(f_D(d)conjugate(f_ε(d)))→|f_D(d)|²>0, proving (F) for all sufficiently small positive ε.

Fix such an ε before choosing its large t threshold. The comparison pair (D,D_ε+td) is far separated, noncongruent, and has nonzero complete residual. Its construction is geometric and noncircular; it is not selected by assuming stationarity. The theorem provides no stationary member of this class, and says so explicitly.

## 9. Hostile scope checks and first open arrow

Equal seeds reduce the complex formula to V1: the additional lower endpoint contributions disappear after taking real parts, not by erasing them prematurely. A zero backward product causes no failure. Nonpositive acute overlap leaves this sign argument inconclusive rather than proving the physical conclusion false. Common translation of both obstacles is an objective symmetry, compatible with the second-only directions used here. Own-domain field evaluation and every component remain intact.

No first unsupported line was identified in V2's scoped proof. The first unsupported original-scope arrow is extension to an arbitrary physical pair outside the positive-overlap, sufficiently large longitudinal-separation subclass. The theorem neither reduces general pairs to that subclass nor excludes distinct exact R=0 pairs generally. Even full P/S would not alone prove the original uniqueness alternative.

Native theorem search was actually performed for the new complex-correlation claim; its three hits were unrelated and were not imported. The raw response is SEARCH_V2_RAW.json. The prior locally extracted primary source was contextual only; the new argument is checked directly. No author or historical acceptance substitutes for a bearing mathematical step.

## 10. Reproduction and disposition

Run the existing interpreter on `staged_continuation/continuation_092/reviews/ANALYSIS/EXACT_COMPLEX_V2_CHECK.py`. Read its actual raw log and JSON result. The same run checks exact V2 hashes and byte equality of the complete inherited C090 proof. All V1 artifacts are preserved; V2 has its own report, status, delta, and dependency graph. No author repair is requested by this audit. No fresh-service verdict is asserted.
