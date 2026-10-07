# R2 independent nonauthor first report — immutable packet01

Terminal verdict: **PROVED**.

This verdict is an explicitly scoped mathematical audit of the two assertions in the bound STATEMENT.md. Part A is correct; Part B is correct. I found no false carrying line or missing carrying estimate in either proof. It is not a service verdict, root adjudication, general CB/SC result, or declaration that the larger research project is complete.

The independent reconstruction was completed and logged at 2026-10-03T18:50:09.0687859Z. This first report is to remain unchanged. No carrying repair was written or accepted, and none is proposed here.

## Identity, binding, and independence

Role: R2, fresh NONAUTHOR reviewer of BOTH claims. Requested model/effort: `gpt-6-astra` / `ultra`; requested fork_context=false. Backend: UNKNOWN. No model test, descendant, verifier-service call, or platform query was made; the requested routing is not an independently measured backend attestation.

All paths below are relative to `results/c018_topology/T011/packet01/`. I computed their SHA256 values locally. Every size and digest in the packet's files manifest matched. The statement and full-proof digests also matched the digests supplied directly in the review request.

| File | Bytes | SHA256 |
| --- | ---: | --- |
| STATEMENT.md | 4075 | `7ccb98e6f93ca1f1049b7a4758bbad4dfabebaabdd2c1f424f5be5cd6654753c` |
| FULL_PROOF.md | 77189 | `325f0532cc3fc40766613c0e788438bf251dd0116109c0f9fed8ad4b5b4e4364` |
| DEPENDENCY_SCOPE.md | 4213 | `8c46ca64323f67f1e6fc4623c13dac104b94520366dd2d0fb21c6fb6d1ab745b` |
| BINDING.json | 4929 | `636b2576b0ebb3f846c8d8aac0555aa4a8d1f7c47ea0619514375c25ad7ec6f3` |
| REVIEW_INPUT.md | 663 | `5eb6df5a00aaddf7ec5d221e7e8cee470103181de099324e80f1c39b4b60ef60` |
| PROOF_A.md | 23681 | `1e3138d18284474f76cc8735c0c68e1fbe704eccf339d3ced09b677e18eee3b9` |
| PROOF_B.md | 18283 | `0b5fa4ed993aa55832b9ff682c2ba70dbb0915adeac435bb8cc7d1881d12d229` |
| dependencies/torus_operator.tex | 26356 | `86aefcd4b15e4bae957fe0d438740f36c02562945307febfdb8135f6a7ec5565` |

Exact decoded-text containment checks also returned true for the complete source, PROOF_A, PROOF_B, and STATEMENT inside FULL_PROOF; source containment required no EOL normalization. The separate dependency's bytes match its manifest digest. I did not read the upstream author/source paths listed in BINDING and cannot independently attest to the contents at those other paths. My object is the supplied, independently hashed packet.

## Exposure chronology

1. Read the reviewer request and its workspace/role restrictions. Obtained the workspace location and the shell's UTC time, 2026-10-03T18:45:39.3682418Z. No outside-workspace file was inspected.
2. Read metadata and computed hashes for the five required input files.
3. Read STATEMENT and DEPENDENCY_SCOPE completely. In an independent command in the same batch, read BINDING and REVIEW_INPUT completely and obtained the FULL_PROOF section index. Both requests returned before the next read; their relative filesystem completion order was not recorded.
4. Read FULL_PROOF completely in ordered, numbered ranges 1–335, 336–642, 643–808, 809–997, and 998–1180. Thus the entire contextual source, not just its four carrying labels, was exposed before the audit conclusion.
5. Reconstructed both mathematical chains independently. Recomputed every file-manifest hash and checked exact containment at 2026-10-03T18:48:25.5974685Z. This request also checked whether my exclusive output directory already existed; it did not. That final optional path query caused shell exit code 1, after all mathematical-input checks had returned successfully.
6. Created only the assigned R2 directory and appended the reconstruction finding to RECONSTRUCTION_LOG.jsonl. Then wrote this first report.

Exposure exception: the required BINDING.json includes transformation metadata containing removed author status strings, including `AUTHOR_RESEARCH` and `Terminal contribution remains NO_NEW_TERMINAL_BRIDGE`. These were supplied inside a required input despite the request's description of no author outcome label. They were not used as mathematical evidence. No author directory, peer review, old/current RESULT or REVIEW report, service record, or historical verdict was read. The proof's statements that sources were previously read or that results agree with historical work were also not used as premises.

## Reconstructed claim A

For fixed finite b,H,h>0 and 0<c<1, the two analytic radial functions are b+H exp(-((omega_3-c)/delta)^2) and b+h+H exp(-((omega_3-c)/delta)^2). At every finite delta>0 they specify the entire sound-soft walls of smooth ball-like, strictly nested materials. For the unchanged coefficient-one plane at any fixed original k>0,d, their complete physical far-field difference has a positive L2 lower bound for all sufficiently small positive delta. The parameters other than delta are fixed before taking that limit.

### Geometry and spaces: correct

FULL_PROOF lines 648–706 give a genuine radial diffeomorphism from a closed ball, identity near the origin, with positive radial derivative. Its tangential radial-graph map is nonsingular as well. The origin creates no coordinate defect. The whole material and boundary are connected, the material is simply connected, and radial escape connects the whole exterior. The difference h of radial functions gives strict compact containment and a positive Euclidean boundary distance for each fixed delta; it does not give a delta-uniform distance, which is not claimed.

The decreasing compact limit is exactly the beta-ball plus the finite conical sheet beta<=r<=beta+H at omega_3=c. Its exterior remains connected by the same radial escape argument, including escape beyond the free screen rim. The larger limit contains the smaller limit, including when h is either greater or less than H.

The ambient space is H1(B_L), not an unweighted H1 space on the whole exterior. For each smooth finite material, being zero a.e. in the material is precisely the zero-extension realization of the full zero Dirichlet wall condition. It is not a PDE extension through solid. The finite spaces increase as delta decreases. Their closed union V_* supplies both recovery for any delta_n->0 and weak-limit closure. Initial sequence elements with delta>=1 cause no issue: their spaces are contained in any sufficiently smaller-delta space.

The screen is not discarded as a zero-volume set. Every compact smooth patch of its interior lies strictly inside each positive-width material, so the continuous interior H1 trace on that fixed patch vanishes throughout the union and its closure. The proof does not assert an H1 trace on a codimension-two edge or identify V_* with a larger postulated screen space. Edge admissibility stays in the closed-union definition. Compact tests off the limiting compact eventually avoid all finite materials; all outer-collar tests are admissible uniformly. These are exactly the space facts subsequently used.

### Sphere operator and Fredholm argument: correct

Lines 712–774 retain every spherical degree and azimuthal index. The positive-real Wronskian makes each outgoing Hankel denominator nonzero and gives Im(t_l)=1/(L^2|h_l(L)|^2). With the surface area factor L^2, the stated flux sum has the correct normalization and is strictly positive for every nonzero trace.

I checked the polynomial recurrence independently: for P_l=z^2|h_l(z)|^2, the equation P_l'''+4(1-l(l+1)/z^2)P_l'+4l(l+1)P_l/z^3=0 yields the displayed positive adjacent-coefficient recurrence and factorial formula. The leading coefficient is ((2l-1)!!)^2. The adjacent-weight inequality and exponential-series bound control the real logarithmic derivative by O(1/l), while the Wronskian controls the imaginary part with factorial decay. Thus T is bounded H^(1/2)->H^(-1/2), and T-T0 is compact with the stated weighted tail estimate. The finite harmonic projections are used to establish operator convergence, not to replace physical scattering.

The load is correctly b_p=partial_r p-T gamma p. Only U-p is outgoing. The far-field coefficient 4pi(-i)^(l+1)g_lm/h_l(L) and its norm identity follow with the stated convention. Density and the spectral bounds give the complete outgoing continuation and far-field map. The usual local exterior regularity and outgoing O(1/r) decay apply outside the fixed sphere; no global H1 assertion is required.

Lines 790–806 use a genuinely coercive Hermitian reference form on the fixed ambient space. Both the negative L2 term and the T-T0 term are compact there. Their restrictions to any of the closed spaces are compact perturbations of an isomorphism, hence Fredholm of index zero. For a homogeneous limiting solution, testing against itself first annihilates the entire sphere trace. Outer-collar tests then give its zero conormal trace. Zero gluing across the sphere and constant-coefficient unique continuation annihilate the solution throughout the connected fluid. Its remaining a.e. support lies in the ball, where it is already zero, or in the measure-zero screen. This is a valid injectivity proof, without assuming absence of an interior material eigenvalue. The same proof works for each finite material.

Inhomogeneous gluing matches both traces of p plus the outgoing continuation. It produces the actual finite-material field and the appropriate limiting field. No source is inserted at the artificial sphere; no value in an opponent's solid is used. The proof does not replace the retained screen by a line source.

### Stability, ray obstruction, and scaling: correct

The uniform inverse in lines 821–835 is proved, not assumed. A normalized approximate-null sequence has a weak limit in V_*. Recovery tests identify that limit as a homogeneous solution, hence zero. Compactness of the perturbation and coercivity then contradict the unit norm. This proves a uniform bound for all sufficiently small delta. Galerkin consistency with the SAME load on nested spaces, followed by recovery, gives strong H1 convergence of the actual zero extensions. The bounded trace and full far-field maps then give strong L2 far-field convergence. This is stronger information than volume-smallness, which is not the argument used.

The decisive source-specific step is lines 849–861. The interval J=(max(b+H,b+h),b+h+H) has length min(H,h)>0. Its conical patch lies in the larger screen but strictly outside the entire smaller compact. Equal full limiting far fields would make the fields agree on the connected common fluid. The larger field's zero screen trace would therefore give a zero analytic trace of the smaller, genuinely fluid field on J. Along each selected ray, real analyticity extends this zero to all r>b+H. That contradicts exp(irc)+O(1/r), whose leading magnitude is one. All trace comparisons occur where the smaller field is physically defined; the larger field is approached only from its own fluid.

Consequently q=||f_b,*-f_b+h,*|| is strictly positive. Strong convergence makes the normalized finite-width gap at least q/2. Under x=Oy/k, the physical far field is k^(-1)f(O^T theta), so epsilon_*=q/(2k) is correct. The limiting screen objects are used only to prove a gap for admissible positive widths.

Part A assessment: **correct**. Incorrect carrying steps: none identified. Carrying gaps: none identified. First unsupported arrow within the asserted A statement: none.

## Reconstructed claim B

For the complete solid tori with fixed tube radii 1 and 2 and common finite major radius R>2, the coefficient-one axial plane produces different full far fields for all sufficiently large finite R. Both materials, both boundaries, and both exteriors are connected; their material fundamental groups are Z, so this is CB and not SC. In addition, the complete smaller-torus field on the larger wall converges uniformly to the complete unit-disk field on radius 2 with error O(R^(-1/2)), and the stated degree-3 coefficient has a fixed strictly positive margin.

### Physical setup and carrying source: correct

Lines 904–925 give the global torus parametrization, both inner-facing and outer-facing walls, normal, and source area h(R+h cos theta)dtheta dphi. The torus central hole belongs to the connected exterior. Strict nesting makes the larger exterior the common fluid and puts its wall entirely in the smaller body's fluid. Rotation invariance follows from invariance of the actual geometry and plane plus exterior uniqueness. It removes only azimuthal modes that are exactly zero; all meridian modes and their finite-R coupling remain.

I reconstructed the four imported blocks from the complete internal source, lines 71–334:

* `ph:ring-kernel`: the substitution t=2B sin(phi/2), including both half-circles and the exact source area, gives rho' J_B/(2pi B). Infinite straight-direction integration gives J_infinity=(pi i/2)H_0^(1), with logarithmic coefficient -1 and the outgoing sign. No alternate DLMF formula is necessary to supply a missing normalization.
* `ph:kernel-estimate`: on [0,sqrt(B)] the O(t^2/B^2) weight error removes the logarithmic singularity in the difference. Its delta derivative has the stated integrable majorant. On the intermediate and infinite tails the phase derivative is bounded away from zero and one integration by parts gives O(B^(-1/2)). The opposite arc has an actual stationary endpoint; retaining a B^(-1/2) neighborhood and integrating its complement gives the same bound. For partial_B, differentiation on the fixed angular interval gives the displayed integrand 2delta^2/r^3+2ik(1-delta^2/r^2). The first term has mass O(1/B), including the limiting concentration 1/B at delta=0. The second has the stated endpoint estimate. The finite-part formula and its derivative have the correct log(8B) and 1/B terms. Only first derivatives, with their finite-part interpretation, are used.
* `ph:source-area`: source-normal differentiation of rho'Phi3 differentiates rho'. Subtracting (n'_u/rho')K_R^S is therefore essential and has the correct sign. On the same source/target circle, partial_n' delta=delta/(2h); together with the first-derivative estimates it gives an integrable error bounded by C(R^(-1/2)+R^(-1)(1+|log delta|)). This proves the claimed C->C norm comparison and retains the common exterior half-identity jump.
* `ph:disk-inverse`: the disk integral terms are compact on C(Gamma_h). Their exact exterior Fourier multiplier is (i pi h/2)H_n^(1)(kh)[kJ_n'(kh)-i eta J_n(kh)]. The Wronskian and real-ODE uniqueness exclude zero for every integer n at positive fixed k,h,eta. Fourier uniqueness of a continuous null density and Fredholm index zero give a bounded full inverse, without an interior Dirichlet nonresonance assumption. The jump-sign argument is also consistent: the interior field is -sigma and obeys partial_n w=i eta w.

All source assumptions used here hold at fixed k=h=eta=1 and B comparable to R. Constants need not be uniform in a shrinking tube radius or in any unexamined sector. The other source modules—multiple-ring cross interactions, central illumination/beam coefficients, small-h nonvanishing, real phase controls, and the Green correction—were read as context and are not certified or imported by this report.

### Actual density and separated target: correct

Lines 976–995 apply the norm-small perturbation to the full C(Gamma1) operator. The Neumann-series order and constants 2M and 2M^2 C_A are correct. The load is precisely -exp(iv), of norm one, with no adjustable phase, coefficient, or density. The resulting potential solves the entire physical three-dimensional trace equation and is the actual scattered field by uniqueness.

The new estimate in lines 999–1035 does not reuse a contact identity at the wrong target. Here 1<=delta<=3. Both the disk fundamental solution and its first derivative are bounded on this separated set. The source-normal derivatives satisfy |partial_n' delta|<=1, partial_n' B=Bn'_u/(2rho')=O(1), and partial_n'(rho'/B)=O(1/R). Since J_infinity is independent of B, the available partial_B J_B estimate also controls partial_B E_B. All differentiated errors are O(R^(-1/2)); the physical area-subtraction term is O(1/R) and is retained. Integrating the complete fixed source circle yields ||B_R-B0||<=C_B R^(-1/2), with no target jump.

Combining this bound with the actual density bound yields exactly K=2M C_B+2||B0||M^2 C_A. Thus the claimed uniform comparison is for the whole trace on the entire moving outer torus, not a truncated response or a fixed central target.

### Strict coefficient and actual far-field contradiction: correct

The plane expansion exp(ir sin theta)=sum J_n(r)exp(in theta) has the stated phase. The complete disk response follows by imposing its zero wall in every mode and selecting outgoing Hankel functions. A single Fourier functional is applied only after that complete response and the finite-R operator error have been established.

The Wronskian sign in lines 1052–1066 is correct: phi=Y_3(1)J_3(r)-J_3(1)Y_3(r) has phi'(1)=-2/pi, so zeta=-phi starts with zeta'(1)=2/pi. Its equation is (r zeta')'=(9/r-r)zeta. This coefficient stays positive on [1,2], preventing a first positive-side zero and yielding zeta(2)>=2log(2)/pi. Algebra gives a3=i phi(2)/H_3^(1)(1). Hence the displayed delta0 is strictly positive with exactly the stated denominator; no numerical Bessel evaluation is needed.

The functional L3 has norm at most one on C(S1). It is a test of the actual trace and makes no incorrect claim about the physical area measure. Therefore |L3(V_R)|>=delta0-KR^(-1/2). The existential finite R_* in Section 6 enforces all inverse estimates and the delta0/2 margin simultaneously, for every real finite R>=R_*.

Equal complete far fields would give equal scattered and total fields on the connected larger exterior. Its whole Dirichlet wall would force the smaller field's trace there to vanish, contradicting this positive coefficient. The smaller field is regular on that wall in its own fluid. There is no extension of the larger field through its solid. Restoring x=Oy/k preserves the original unit plane and yields the stated positive finite physical dimensions and far-field inequality.

Part B assessment: **correct**. Incorrect carrying steps: none identified. Carrying gaps: none identified. First unsupported arrow within the asserted B statement: none.

## Source limits, original target, and reproducibility

The A proof cites Chandler-Wilde, Hewett, Moiola and Besson, DOI 10.1007/s00211-021-01182-y, arXiv:1909.05547, Definition 2.2/Lemma 2.5, for method provenance. The packet supplies the abstract statement and the complete specialized proof. I checked that proof directly; I did not access the absent public PDF or attest to its exact bibliographic wording or the author's prior-reading assertion. A's conclusion does not need an uninspected planar-screen theorem. Standard trace, zero-extension, compact embedding, Lax–Milgram, Fredholm, Fourier uniqueness, Green identities, outgoing expansion, and constant-coefficient analytic continuation are used within their ordinary stated scopes.

The frozen B dependency is fully present and was checked at the source-proof level. Source theorem names and any historical agreement are not premises. The author-relative navigation pointers in the prose were not followed; the supplied identical dependency is the reviewed source. No unrelated C095 conclusion is promoted.

The first unsupported extension beyond this object is the arrow **these two family-specific fixed-plane exclusions -> a conclusion for unrestricted CB/SC materials**. Neither proof supplies that arrow. They also do not construct an equal-data pair or a return-control inverse. In A, delta_*, q, and epsilon_* are existential and fixed-parameter only. In B, the wall-coefficient margin does not establish an R-uniform positive far-field norm gap; that would require an additional quantitative continuation estimate. Moderate-width/moderate-R claims and simultaneous parameter retuning are outside the result.

To reproduce this audit: recompute the eight digests; read all 1180 lines of FULL_PROOF; check A's geometry, space convergence, sphere coefficients, compact form, limit injectivity, inverse contradiction, trace/ray argument, and k scaling in that order; then check the four source blocks, B's physical normal/area formula, the full inverse, separated-target derivatives, degree-3 Wronskian sign, and common-fluid contradiction. All mathematical estimates here were checked analytically. Machine computations were limited to metadata, SHA256, and exact text containment; no floating scattering, special-function computation, scan, optimization, sweep, formalization, or model-backed helper was used.

Before this first-report write, eleven shell requests had returned: ten with exit code zero and one with the absent-output-directory status described above. No request was pending. Owned author/reviewer/helper contexts opened: zero. Descendant requests: zero. Memory/search/service/Goal/Git/GitHub requests: zero. Hidden global queues remain UNKNOWN. The exact request/exposure account and local closeout checks are recorded separately in this same exclusive directory so this first report need never be revised.
