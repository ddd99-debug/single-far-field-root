# R1 first independent report: packet01, c018_topology/T011

Frozen after independent reconstruction of BOTH complete claims. This file is the first report and must remain unchanged.

**Terminal verdict: PROVED.**

This is an independent informal mathematical audit conclusion for exactly assertions A and B in the bound packet. Both are correct at their stated scope; no carrying false step, missing estimate, or unsupported implication was found. It is not a verifier-service verdict, formal proof, root adjudication, archive decision, or conclusion about the full original CB/SC target.

Role: fresh NONAUTHOR reviewer R1. Requested gpt-6-astra, reasoning_effort ultra, fork_context=false. Backend UNKNOWN; no backend identity was tested or inferred. No descendants, author work, peer consultation, or theorem-service call. The reviewer has not supplied or accepted a carrying repair.

## 1. Exact object and integrity

All paths below are relative to results/c018_topology/T011/packet01. I independently recomputed the bytes and SHA256 values, rather than copying an acceptance label. All seven files listed in BINDING.json match their recorded lengths and hashes. The two assignment-specified hashes also match.

| File | Bytes | Independently observed SHA256 |
|---|---:|---|
| STATEMENT.md | 4075 | 7ccb98e6f93ca1f1049b7a4758bbad4dfabebaabdd2c1f424f5be5cd6654753c |
| FULL_PROOF.md | 77189 | 325f0532cc3fc40766613c0e788438bf251dd0116109c0f9fed8ad4b5b4e4364 |
| PROOF_A.md | 23681 | 1e3138d18284474f76cc8735c0c68e1fbe704eccf339d3ced09b677e18eee3b9 |
| PROOF_B.md | 18283 | 0b5fa4ed993aa55832b9ff682c2ba70dbb0915adeac435bb8cc7d1881d12d229 |
| DEPENDENCY_SCOPE.md | 4213 | 8c46ca64323f67f1e6fc4623c13dac104b94520366dd2d0fb21c6fb6d1ab745b |
| dependencies/torus_operator.tex | 26356 | 86aefcd4b15e4bae957fe0d438740f36c02562945307febfdb8135f6a7ec5565 |
| REVIEW_INPUT.md | 663 | 5eb6df5a00aaddf7ec5d221e7e8cee470103181de099324e80f1c39b4b60ef60 |
| BINDING.json | 4929 | 636b2576b0ebb3f846c8d8aac0555aa4a8d1f7c47ea0619514375c25ad7ec6f3 |

The complete embedded TeX source agrees with the standalone source after terminal whitespace removal. The complete standalone PROOF_A, PROOF_B and STATEMENT texts occur in FULL_PROOF. These textual comparisons supplement, rather than replace, the byte hashes. PACKET_HASH_CHECK.json contains the returned computation and VERIFY_PACKET.ps1 its reproducible source. Its recorded check time is 2026-10-03T18:51:26.4045652Z.

The immutable joint assertion fixes arbitrary k>0, d in S2, a rotation Oe3=d and the coefficient-one incident exp(ik d dot x). Only x=Oy/k is used to normalize. The physical far-field convention is exp(ikr) f(theta)/(4pi r). Both scattering problems impose zero total trace on the complete own material boundary and retain their complete complex far fields.

## 2. Exposure and request chronology

I first read STATEMENT, DEPENDENCY_SCOPE, BINDING and REVIEW_INPUT completely. The subsequent clock observation was 2026-10-03 18:45:35 UTC. I then read all 1180 lines of FULL_PROOF in consecutive blocks 1-240, 241-490, 491-735, 736-960 and 961-1180. Thus I read the complete torus source, including its unused modules, both proofs and the joint conclusion. Only afterward did I read the permitted standalone packet source and PROOF_A/PROOF_B for inclusion comparisons.

BINDING's prescribed transformation metadata contains old operational strings including AUTHOR_RESEARCH, pending review, and NO_NEW_TERMINAL_BRIDGE. This was an unavoidable exposure within the explicitly required packet, not a read of an author outcome file. Those strings and intrinsic operational prose in FULL_PROOF were not evidence for correctness. No source path under an author directory named by the metadata was opened. No peer, historical/current RESULT/REVIEW, service record, or historical acceptance was consulted. No file outside this workspace was read. Outputs were written only in the assigned R1 directory.

Before this report-writing request, nine exec_command requests and two clock requests had returned normally, with no asynchronous request pending. One in-process discovery of memory-tool metadata occurred; no memory MCP operation was issued. The current request writes this report. FINAL_ACCOUNT.json will record final tool accounting after the write/readback sequence. Descendants, model requests launched by R1, author requests owned by R1, peer requests, theorem-service requests, external-search requests and numerical-scattering requests are all zero. Hidden global queues remain UNKNOWN, not zero by inference.

The assignment reports that the authors were closed before this review; I did not inspect or independently verify their lifecycle. I own no author context to close. EXPOSURE_AND_COMPUTATION.md records individual returned tool-response identifiers and read ranges.

## 3. Reconstruction of A: statement and hypotheses

For each fixed finite b,H,h>0 and 0<c<1, set beta=b or b+h and

    R_beta,delta(omega)=beta+H exp(-((omega3-c)/delta)^2),
    D_beta,delta={r omega:0<=r<R_beta,delta(omega)}, delta>0.

The claim is that there exist delta_*>0 and epsilon_*>0 depending on these fixed data (and the fixed physical normalization) such that the norm of the difference of the two complete physical far fields is at least epsilon_* for every 0<delta<delta_*. Every finite member is a smooth ball-like SC and CB material, with connected whole boundary and exterior. The closures are strictly nested and the two walls are disjoint, with positive Euclidean separation for each fixed delta. Uniform separation as delta tends to zero is not claimed.

The additional proof assertion is strong ambient H1 convergence of the actual own-material zero extensions on one fixed enclosing ball, and strong full far-field convergence. The limiting screen-bearing support is an auxiliary energy limit, not an admissible finite obstacle or a constructed same-data pair.

### A1. Geometry and all fluid domains

The positive analytic radial function is a complete embedded sphere. The supplied radial map with cutoff chi is the identity near the origin and has radial derivative at least one. On every ray it is a strictly increasing bijection onto the required radial interval; angular directions are unchanged. It therefore gives a smooth ball diffeomorphism, not merely a local parametrization. Since the two radial functions differ by h, the smaller compact lies in the larger open body. Compactness gives positive distance for a fixed delta.

As delta decreases, the compact materials decrease to

    K_beta,*=closed B_beta union {r omega: beta<=r<=beta+H, omega3=c}.

The pointwise radial intersections give exactly this closed support. In each complement an outward radial path reaches a common enclosing sphere. The same argument works inside the chosen B_L because L exceeds every support radius. Thus both the full complement and its portion inside the enclosing sphere are connected. Raywise inclusion proves K_b,* subset K_b+h,* and makes the larger complement the common fluid. No fluid component is omitted.

### A2. Energy spaces, recovery, screen traces and edges

V_beta,delta is the closed subspace of H1(B_L) vanishing a.e. in the finite material. Smooth-wall zero-trace extension identifies it exactly with the physical finite exterior energy space. No assertion that the zero extension satisfies Helmholtz in the solid is made or needed.

The decreasing materials give increasing spaces as delta decreases. Their closed union V_beta,* gives both required convergence properties: a fixed union element belongs to every sufficiently late space along any delta_n->0, so a density/diagonal argument produces strong recovery; every finite space lies in the closed linear V_beta,*, which is weakly closed. This argument does not require delta_n to be monotone.

Every compact interior conical patch lies inside every finite material. Each finite-space function is therefore zero in a neighborhood of that patch. The bounded interior H1 trace map passes zero trace to the closure. Vanishing in B_beta passes by L2 convergence. A compact set disjoint from the decreasing compact limit is eventually disjoint from every sufficiently small material, which supplies all compactly supported fluid tests. A common outer collar supplies unrestricted sphere tests.

The proof deliberately does not identify V_beta,* with a larger postulated crack space. Consequently no edge-density theorem, deletion of an edge condition, or volume-small approximation is being assumed. The ambient H1 closure is the actual limit space, including whatever restrictions the finite edges impose. The subsequent argument requires only the proved interior sheet traces. There is no extra source in the open fluid: compact fluid tests give the homogeneous Helmholtz equation there.

### A3. Complete sphere DtN, polynomial estimate and flux

For normalized frequency one, the outgoing radial solution is h_l=j_l+i y_l and t_l=h_l'(L)/h_l(L). The Wronskian j_l y_l'-j_l' y_l=1/L^2 gives nonzero h_l(L) and Im(t_l)=1/(L^2 |h_l(L)|^2). Including surface area L^2 gives exactly

    Im <Tg,g> = sum_l,m |g_lm|^2/|h_l(L)|^2.

There is no lost m sector and equality forces every coefficient to vanish.

I recomputed the positive-polynomial calculation. For P_l(z)=z^2|h_l(z)|^2 and a=l(l+1), the radial ODE yields

    P_l'''+4(1-a/z^2)P_l'+4a P_l/z^3=0.

The finite Hankel polynomial gives constant term one and only even inverse powers in its modulus square. Equating coefficients yields

    A_l,m+1/A_lm=(2m+1)(l-m)(l+m+1)/(2(m+1)),
    A_lm=((l+m)!/(l-m)!)(2m)!/(4^m(m!)^2).

Both the recurrence and factorial formula have the stated signs and normalization. With w_m=A_lm z^(-2m), the ratio bound is at most 2z^2/[(l+1)(l-m+1)]. Iteration gives w_(l-q)/w_l<=alpha^q/q!, alpha=2z^2/(l+1). Hence the weighted deficit from degree l is at most alpha exp(alpha). Logarithmic differentiation yields

    Re(h_l'/h_l)+(l+1)/z = sum_m (l-m)w_m/(z P_l).

The imaginary part is 1/P_l, bounded by z^(2l)/[(2l-1)!!]^2. At fixed L these estimates prove the claimed O_L(1/(l+1)) correction to the Laplace multiplier. The weighted operator tail from H^(1/2) to H^(-1/2) is consequently O_L((N+1)^(-2)). This is a compact full operator, not a truncated physical solve.

The far-field coefficients 4pi(-i)^(l+1)g_lm/h_l(L) agree with the chosen convention. Their squared norm equals 16pi^2 times the flux. Density extends the formula to the complete trace space. Applying T to U-p, rather than U, gives precisely b_p=partial_r p-T gamma p. The outgoing continuation has the standard O(1/r) decay on rays, obtained from a smooth surrounding-sphere representation.

### A4. Existence, uniqueness and actual uniform inverse

The reference form a0 is continuous Hermitian coercive on the fixed ambient H1, with a0(u,u)>=||u||_H1^2. Its difference from a is compact: Rellich handles the volume term and A3 handles the composed trace/DtN term. Restriction to any of the specified closed spaces therefore has index zero; the coercive reference supplies the isomorphism, not an unproved Helmholtz inverse.

For a homogeneous solution on the limiting space, the imaginary part forces zero outer trace. The common outer collar tests supply zero conormal trace as well. Weak gluing to zero across the smooth sphere introduces no surface source. Local Helmholtz analyticity and connectedness force zero throughout the fluid. Vanishing in the ball and the remaining sheet's measure zero then force zero as an ambient H1 element. The identical finite-space reasoning applies to each finite smooth obstacle. Thus every required restriction is invertible. This uses neither a shell eigenvalue assumption nor continuation through material.

For the inhomogeneous problem, the same collar equation matches both traces to p plus the outgoing solution with trace gamma u-gamma p. This constructs the actual full finite field and the stipulated auxiliary limiting field, without global unweighted exterior H1 membership.

If the inverse norms diverged as delta->0, normalized vectors with vanishing residual would have a weak limit in V_beta,*. Strong recovery tests give a homogeneous limiting solution, hence zero. Compactness then makes a1(v_n,v_n)->0; the vanishing residual makes a(v_n,v_n)->0. Coercivity contradicts their unit H1 norms. This is a proof of eventual uniform boundedness, not an assumption.

Recovery z_delta->u_* and V_beta,delta subset V_beta,* give the exact common-load identity

    a(u_delta-z_delta,w)=a(u_*-z_delta,w), w in V_beta,delta.

The proved uniform inverse gives strong H1 convergence. Sphere trace continuity and the complete far-field map give strong L2 far-field convergence. No quantitative width rate or simultaneous-parameter bound has been introduced.

The Chandler-Wilde/Hewett/Moiola/Besson abstract Mosco/compact-perturbation lemma is provenance only in this audit: its relevant assertion is fully stated in the packet, and the specialized argument just checked establishes every needed part directly. I have not independently read the public full paper in this context, and do not claim bibliographic or full-paper verification. No absent paper step is carrying the conclusion.

### A5. Limiting mismatch and finite physical gap

If the limiting far fields agreed, all outgoing coefficients of their difference would vanish outside a sphere. Continuation gives equality exactly in the connected common fluid G_b+h,*.

The exposed radial interval

    J=(max(b+H,b+h), b+h+H)

has length min(H,h)>0. Its cone patches are interior patches of the larger sheet but are beyond the entire smaller support. Thus U_b,* is a genuine analytic fluid field near each such patch. Equality on the common fluid and the larger zero sheet trace force its analytic trace to vanish there. No opponent-solid evaluation is used.

Along a fixed direction omega3=c, U_b,*(r omega) is real analytic on (b+H,infinity). Vanishing on J therefore propagates along that entire ray. This contradicts exp(irc)+O(1/r), whose modulus is eventually at least 1/2. Hence the limiting far-field difference has a strictly positive L2 norm q. Strong convergence gives a lower bound q/2 for all sufficiently small positive delta. Returning to x=Oy/k multiplies the far field by 1/k and rotates its argument, so epsilon_*=q/(2k) is correct.

**A assessment:** correct. No incorrect carrying assertion or gap found. First unsupported arrow within the stated A theorem: none identified. Extensions to other geometries, moderate widths, or uniform parameter retuning are not established.

## 4. Reconstruction of B: statement and hypotheses

For fixed normalized tube radii one and two, and finite R>2,

    D_R,1={(rho-R)^2+z^2<1},
    D_R,2={(rho-R)^2+z^2<4}.

The claim is existence of a finite R_*>2 such that all finite R>=R_* give different complete physical far fields for the same original coefficient-one plane. It additionally asserts the complete trace estimate ||V_R-V_disk||_C<=K R^(-1/2), with finite constants at these fixed parameters, and the positive degree-three coefficient bounds specified in STATEMENT. It does not assert a uniform positive far-field norm gap.

### B1. Geometry, own and common fluid, actual source

Since R>h, the displayed map from S1 times the open disk of radius h is a global diffeomorphism onto the material. The material and whole analytic torus wall are connected; the fundamental group is Z, so this is CB and not SC. In the meridian half-plane the removed disk is separated from the axis. Paths around that disk to the axis and infinity establish connectedness of the complete fluid, including the central hole. The larger material contains the smaller closure, and its fluid is precisely the common fluid.

The source area is h(R+h cos theta) dtheta dphi and the physical normal is (cos theta cos phi, cos theta sin phi, sin theta). The actual plane trace is exp(iv). Neither source amplitude nor phase is controlled. Exterior uniqueness gives exact rotational invariance; all meridian degrees remain. Existence of the radius-one actual solution is also explicitly provided by the complete large-R combined-field inverse below. The usual smooth sound-soft exterior problem is well posed for the outer torus as well; the same fixed-positive-radius source argument is available at radius two if needed. No interior Dirichlet nonresonance is involved.

### B2. Exactly four carrying torus source blocks

I checked the proofs, not their lemma labels. The only carrying blocks are ph:ring-kernel, ph:kernel-estimate, ph:source-area and ph:disk-inverse, with the definitions preceding them. Their exact usage fixes k=1, source radius h=1, eta=1, and a single common ring major radius R. The kernel derivative bounds hold for fixed D, used here with D=3.

For target and source meridian points, set rho=R+u, rho'=R+u', B=sqrt(rho rho'), delta=|s-s'|. Direct distance subtraction gives |x-y|^2=delta^2+4B^2 sin^2(phi/2). Including source area and both halves of the azimuthal circle gives exactly

    K_R^S=(rho'/(2pi B)) J_B(delta),
    J_B(delta)=integral_0^(2B) exp(i sqrt(delta^2+t^2))
               /[sqrt(delta^2+t^2) sqrt(1-t^2/(4B^2))] dt.

The infinite-line comparison has the normalization J_infinity=(pi i/2) H_0^(1)(delta), hence Phi2=i H_0^(1)/4. Integrating the regulated three-dimensional fundamental solution in one direction, then using the radial equation, logarithmic normalization and outgoing branch gives this constant and sign. The packet also displays the equivalent hyperbolic integral. No alternate undocumented sign convention is used.

I independently checked the error estimates in the source. With L_B=sqrt(B), the local weight error is O(t^2/B^2), giving O(L_B^2/B^2) for the value. For its delta derivative, multiplication by t^2/B^2 makes delta(r^(-2)+r^(-3)) integrable; the remaining delta log(1+L_B/delta)/B^2 term tends to zero at the diagonal. The infinite and intermediate tails have nonzero phase derivative and give O(1/L_B); their delta derivatives have the required absolute bound. The opposite arc is not omitted: in t=2B sin theta coordinates its bounded-variation amplitude and terminal stationary interval of length B^(-1/2) give O(B^(-1/2)), including the complementary integration-by-parts bound. These estimates are uniform for 0<=delta<=D.

Differentiating on the fixed theta interval gives exactly

    partial_B J_B = integral exp(i r)
      [2delta^2/r^3+2i(1-delta^2/r^2)] dtheta,
    r^2=delta^2+4B^2 sin^2(theta).

The first term has integral O(1/B), and its diagonal limiting mass is 1/B, not zero. Splitting the second at theta=B^(-1/2) and at the opposite stationary endpoint gives O(B^(-1/2)). The finite-part formulas retain precisely the 1/B concentration. Thus the required continuous finite-part value/first-derivative statements are supported. Higher diagonal smoothness is neither obtained nor used.

Differentiating the averaged single layer differentiates its source factor rho'. Removing that extra derivative gives the physical identity

    K_R^D=partial_n' K_R^S-(n'_u/rho')K_R^S.

On the same source/target circle, partial_n' delta=delta/(2h), partial_n' B=B n'_u/(2rho') and partial_n'(rho'/B)=(rho'/B)n'_u/(2rho'). Substitution gives the asserted difference majorant C[R^(-1/2)+R^(-1)(1+|log delta|)]. The logarithm is uniformly integrable on the fixed circle, including its small diagonal strips. Thus the complete C-to-C same-wall operators converge in norm, with their common +1/2 exterior jump preserved.

For the fixed disk inverse, removal of integrably small diagonal strips gives compact K2 and S2 on C(Gamma1), hence index zero for A0=1/2 I+K2-i S2. The exact exterior Fourier multiplier is

    tau_n=(i pi h/2) H_n^(1)(kh)[kJ_n'(kh)-i eta J_n(kh)].

I checked the sign against the source-normal double layer and the exterior jump. The Hankel factor cannot vanish on the positive real axis by the Wronskian. The real J_n,J_n' cannot vanish simultaneously by their radial ODE. Thus every Fourier coefficient of a continuous null density vanishes. This proves injectivity without a density regularity assumption; Fredholm index zero supplies surjectivity and a bounded complete inverse. Nonvanishing individual multipliers alone is not being used to assert a bounded inverse without Fredholm theory.

### B3. Finite-R actual density and NEW separated target

At fixed radius one, ||A_R-A0||<=C_A R^(-1/2) and M=||A0^-1|| is finite. For sufficiently large R the complete operator Neumann series gives ||A_R^-1||<=2M and ||A_R^-1-A0^-1||<=2M^2 C_A R^(-1/2). Applying this to the exact trace exp(iv), of C norm one, proves the displayed bounds for sigma_R and sigma_R-sigma0. These are full densities on C(Gamma1), including finite-R meridian coupling.

For source radius one and target radius two, delta lies in [1,3], rho in [R-2,R+2] and rho' in [R-1,R+1]. All are in the imported fixed-D range, and B is comparable to R. On this separated compact the correct derivative is

    partial_n' delta=((s'-s) dot n')/delta, with modulus at most one,

not the same-circle contact identity. Both partial_delta E_B and partial_B E_B are available from the proved source estimates, while partial_n' B=O(1) and the prefactor derivative is O(1/R). Phi2 and its first derivative are bounded here. The area correction is retained and is O(1/R). Every single/double-layer kernel error is therefore O(R^(-1/2)). Integrating over the fixed length 2pi source circle proves ||B_R-B0||<=C_B R^(-1/2), with no target jump.

Writing both total traces with the identical incident exp(2i sin theta) cancels their incident terms. The two operator/density errors give exactly

    ||V_R-V_disk||_C <= [2M C_B+2||B0|| M^2 C_A] R^(-1/2).

This is a complete physical trace estimate; no physical target area has been substituted for a test-functional measure, and no finite scattering expansion was solved.

### B4. Full disk response, degree-three sign and margin

The original plane has the exact expansion exp(ir sin theta)=sum_n J_n(r)exp(in theta). Solving every radial outgoing channel and imposing the complete unit-circle zero wall gives the stated full response coefficient J_n(r)-J_n(1)H_n^(1)(r)/H_n^(1)(1). At r=2 this is the Fourier expansion of the smooth actual disk field, not a finite-mode approximation.

For phi(r)=Y_3(1)J_3(r)-J_3(1)Y_3(r), the Wronskian gives phi'(1)=-2/pi. Thus zeta=-phi has zeta(1)=0 and zeta'(1)=2/pi. The Bessel equation gives

    (r zeta')'=(9/r-r)zeta.

The coefficient is strictly positive on [1,2]. A first-zero argument therefore keeps zeta positive after 1 and gives r zeta'>=2/pi. Integration yields zeta(2)>=2log(2)/pi. Direct numerator expansion verifies

    a3=J_3(2)-J_3(1)H_3^(1)(2)/H_3^(1)(1)
       =i phi(2)/H_3^(1)(1).

Consequently |a3|>=delta0=2log(2)/(pi |H_3^(1)(1)|)>0 with the correct sign and denominator. No floating Bessel evaluation is used or required.

The functional L3 has norm at most one on C(S1). Applied after the complete actual trace estimate, it gives |L3(V_R)|>=delta0-K R^(-1/2), hence at least delta0/2 for all sufficiently large finite R. Taking the stated existential R_* larger than the finitely many constants is legitimate. There is no source-mode freedom and no diagonalization assumption for the finite torus operator.

### B5. Same-plane physical contradiction

If the complete far fields agreed, Rellich plus continuation would identify the total fields in G_R,2, their connected common exterior, since the incident is identical. The actual outer sound-soft trace then makes the smaller body's field zero on the whole outer wall. That wall is contained in the smaller body's fluid, so this is a legal ordinary smooth trace of U_R,1. It contradicts the nonzero L3 coefficient. No value of the larger body's field inside its solid is taken.

The fixed rotation/scaling preserves this contradiction, the unit plane, and the CB/not-SC topology. All dimensions remain finite and positive. The estimate concerns the moving outer torus trace. It supplies no R-uniform quantitative continuation estimate from far field to that trace, and therefore no R-uniform positive far-field norm bound. The packet correctly does not assert one.

**B assessment:** correct. No incorrect carrying assertion or gap found. First unsupported arrow within the stated B theorem: none identified. The four reused source blocks are sufficient at their actual assumptions; the separated-target estimate and degree-three margin are genuinely checked additional steps.

## 5. Dependency exclusions, scope and non-carrying observations

The remaining torus source modules were read for context but are not carrying: finite cross-component interactions, central plane/beam coefficient synthesis, the small-radius nonvanishing tail argument, real periodic radius controls, and regular Green correction. Their uses elsewhere, any central inverse or numerical certificate, and any degree/global terminal claim have not been accepted by this review. There is only one torus in each scattering problem here. No unused conclusion can be promoted from this report.

Part A's only specialized external-literature citation is method provenance with a complete direct specialized proof. Part B's four internal-source proofs are supplied and were reconstructed. Ordinary trace/zero-extension, compact embedding on a bounded smooth ball, coercivity, compact Fredholm theory, Helmholtz analyticity, layer jumps, Fourier uniqueness and outgoing exterior uniqueness are used within their standard domains. No new public theorem or unavailable corpus is needed to close a carrying step.

The reference in Part B to evidence/C095_TORUS_OPERATOR_EXACT.tex and the Part A pointer to authors/A/downloads are source-navigation remnants. I did not open those paths. They create no missing mathematical dependency in this packet because the complete carrying internal source is actually embedded and independently hash-bound; the abstract convergence argument is proved directly. This is a navigation observation, not a carrying correction.

The original-target scope is exactly two family-specific exclusions. A is SC/CB for the specified aligned Gaussian family at sufficiently small positive widths. B is CB but not SC for these fixed tube radii at sufficiently large finite R. Neither supplies a same-data pair, general CB/SC uniqueness, a physical return inverse/control bridge, simultaneous-parameter uniformity, or a new local branch. No mathematical claim about those original full quantifiers is promoted.

**Single first open arrow beyond the reviewed object:** these two family-specific exclusions -> the original unrestricted CB/SC target. This implication remains unsupported and is not part of the packet theorem. Within the two exact frozen assertions no first unsupported line was found.

## 6. Computation, reproduction and disposition

No numerical experiment, residual, mode cutoff, interval certificate, model consensus or historical verdict contributed to this conclusion. Machine computations were limited to SHA256/byte checks, line counting, text inclusion checks and local report serialization. All mathematical checks above are analytical reconstructions. There was no Lean or verifier-service invocation.

Reproduce the integrity checks by running VERIFY_PACKET.ps1 from the workspace root and comparing PACKET_HASH_CHECK.json. Reproduce the mathematical audit by following A1-A5 and B1-B5 above against the bound FULL_PROOF and its internal source. The steps explicitly identify the relevant identities, norms, positivity arguments and hypotheses.

No repair is proposed or accepted. This first report is frozen on packet01 only. Any changed carrying bytes require a new independent review object; this report cannot transfer acceptance to later edits. Lead/root retain responsibility for any second independent review, actual service request, root adjudication and archive action. R1 returns normally after saving and reading back its assigned artifacts.