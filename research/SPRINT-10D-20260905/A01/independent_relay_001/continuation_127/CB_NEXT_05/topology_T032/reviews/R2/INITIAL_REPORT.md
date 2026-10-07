# R2 — independent initial reconstruction of T032/candidate001

**Terminal verdict: PROVED — restricted to the frozen scoped response theorem.**

**FIRST unsupported implication in that theorem: NONE.** This is a native, informal mathematical correctness finding on the complete declared object. It is not a proof-service response, formal verification, root acceptance, claim-ledger promotion, or a conclusion about the original CB/SC problem.

I independently reconstructed the operator calculation, the source identification, the nonlinear estimate, the amplitude selection, and the entire fixed-B observation argument. No carrying repair or additional theorem was needed. The reconstruction below spells out applications already present in the frozen proof; it does not replace that proof with a reviewer-authored candidate.

The scope includes the connected **own exterior** used explicitly in DEPENDENCIES.md, line 7, and throughout PROOF.md. I read STATEMENT.md's reference to the “three connectedness conditions” as applying to the material, its entire boundary, and its own exterior. In particular, this finding does not extend the statement to a connected material with an unaccounted-for closed fluid cavity. Making those three connectedness hypotheses separately explicit in STATEMENT.md would improve its wording.

## 1. Object, independence, and exposure

The validation object was the following eight files, all read in full:

| File under candidate001 | Actual lines read | Status |
|---|---:|---|
| STATEMENT.md | 1–45 | FULL |
| PROOF.md | 1–167 | FULL |
| DEPENDENCIES.md | 1–31 | FULL |
| PRIOR_SOURCE_BINDING.json | 1–32 | FULL |
| FROZEN_BINDING.json | 1–46 | FULL |
| priors/C067_SECOND_JET_MATHEMATICS.md | 1–189 | FULL |
| priors/C067_SIGN_MATHEMATICS.md | 1–268 | FULL |
| priors/C099_CORRUGATION_MODEL.md | 1–37 | FULL |

I also read all 28 lines of data/c018_topology/T032.refs/BOUNDARY.json for the time and role boundary. No other reviewer report, author/ROOT opinion, current RESULT, original historical report body, or historical verdict was read. References inside the extracts to companion RESULT files were not followed. No conclusion below treats such a reference as a theorem.

The requested role was new nonauthor R2, gpt-6-astra, reasoning_effort max, fork_context=false, with no descendants. Those are request facts; backend/model execution identity was not independently tested. No memory, search, fresh-verification, Goal, Git, account, configuration, database, service-change, permission, Lean, installation, or numerical-scan operation was performed. No public source body was read, uploaded, or used. There is consequently no public-body exposure needing a LOCAL_ONLY designation.

The exact original-source hashes and intervals in PRIOR_SOURCE_BINDING.json are provenance assertions of that supplied file. I independently hashed the supplied extracts and checked them against the frozen manifest. I did not independently hash or read the original historical files. This distinction is recorded in READ_SCOPE.json and INPUT_BINDING.json.

## 2. Exact statement clauses reviewed

The following reproduces the mathematical clauses of STATEMENT.md, retaining its quantifiers, normalization, and exclusions.

### C0 — exclusion of a matching or terminal assertion (line 3)

> This is a proposed scoped nonlinear response statement. It does not assert an equal-data pair, a matching inverse, a near-root, new uniqueness coverage, or CB/SC completion.

### C1 — fixed physical source and complete operators (lines 5–9)

> Fix k>0, d in S2, and the coefficient-one incident p(x)=exp(ik d.x). Let D be a nonempty bounded one-sided C-infinity material in R3 with connected material, entire boundary Gamma and own exterior G. Let U_D=p+s_D be its actual sound-soft total field, with only s_D outgoing. Write q=partial_nu U_D, where nu points from material into fluid, H=div_Gamma nu, and Lambda_D for the COMPLETE outgoing exterior Dirichlet-to-normal operator. Let E_D be the complete outgoing Dirichlet solution operator. Far fields use
>
>     E_D[z](r theta)=exp(ikr) T_D[z](theta)/(4pi r)+O(r^-2).
>
> For sigma>0 put K_sigma={zeta in C3:zeta.zeta=1, |Im zeta|<=sigma}, and use the supremum norm Y_sigma on this compact set for the holomorphic extension of a far field. No boundary analyticity is assumed.

### C2 — supported real profiles (lines 11–20)

> There are a relatively compact nonzero-q wall patch, real a in C_c-infinity of that patch, and a real smooth phi with |grad_Gamma phi|>0 on its support, such that
>
>     J=Im(bar(q) grad_Gamma q), e=grad phi/|grad phi|,
>     r=div_Gamma[a^2 |grad phi|^-1 (I-e tensor e)J]
>
> is not identically zero. Division by q below occurs only on this supported patch; all other normal zeros remain. Define real profiles
>
>     h_N=a cos(N phi),
>     g_N=H h_N^2+2h_N Re(Lambda_D(q h_N)/q),
>     W_N=-E_D[q h_N].

### C3 — amplitude (lines 22–25)

> For each positive integer N, m_N=||W_N^infinity||_Ysigma is positive and decreases faster than every fixed negative power in the sense m_N=O(N^-L) for every L. Set
>
>     t_N=sqrt(N m_N), epsilon_N=t_N^2/N=m_N,
>     rho_N=t_N h_N+(t_N^2/2)g_N.

### C4 — actual geometry and whole-output limit (lines 27–31)

> For all sufficiently large N the SINGLE real normal graph x -> x+rho_N(x)nu(x) bounds a lawful material D_N, related to D by a smooth ambient diffeomorphism equal to the identity outside a fixed collar. Its topology and all three connectedness conditions are preserved. Moreover rho_N tends to zero in every fixed C^m seminorm. Its ACTUAL same-p scattered far field satisfies
>
>     (F_D_N-F_D)/epsilon_N -> G_D=(i/4)T_D[r/bar(q)] !=0
>
> in Y_sigma. In particular every angular mode is included. Epsilon normalizes the response increment; it never changes the incident coefficient.

### C5 — exact image only (lines 33–37)

> The limiting G_D is not in the EXACT single-wall real first-derivative image
>
>     { -T_D[q h]: h in C-infinity(Gamma;R) }.
>
> No assertion about the closure of this image or a bounded inverse is made.

### C6 — fixed-B observation with its own amplitude (lines 39–43)

> There is also a complete fixed-observation version. Let closure(A) be strictly inside another lawful material B, with positive gap and connected shell, and apply the construction to D=A while keeping the entire B fixed. Use the observation norm X defined in the proof, containing Y_sigma and a small complex neighborhood of a fixed real collar of the ENTIRE B wall. Define m_N, t_N and epsilon_N with THIS X norm of W_N. Then the same actual graph construction satisfies
>
>     (U_A_N-U_A)/epsilon_N -> V=(i/4)E_A[r/bar(q_A)]
>
> in X, hence its complete B value and same-oriented normal traces converge in every fixed C^m norm. The limiting Cauchy pair is nonzero. The original positive separation, the two materials' topology and all CB conditions remain. SC is preserved if present at the base.

### C7 — explicit application boundary (line 45)

> Thus the actual fixed-B mismatch has an expansion by that specific generated Cauchy pair. The target mismatch is not shown to be its negative or in a controllable cone. This fixed-B assertion does not extend to the same-scale joint moving-wall residual: that residual contains h_B(q_B+Lambda_B f), with f=U_A|B, already at first order. No cumulative matching iteration, protected matched range, or distinct equal-data endpoint is asserted.

## 3. Independent verification reconstruction

### 3.1 The physical forward map retains the original source

Let O=B_R minus closure(D), with the exact outgoing sphere outside the deformation collar. Extend a real graph by

    Psi_rho(y+s nu(y)) = y + [s+eta(s)rho(y)]nu(y).

The extension is linear and bounded from C1(Gamma) to W1,infinity, and becomes the identity outside the fixed collar. For small C1 norm, the global derivative is uniformly close to the identity, giving a globally invertible, orientation-preserving map; smooth rho gives a smooth map. This is an ambient deformation of the original material and its fluid, not a replacement source problem.

The pulled *total* field belongs to X0={u in H1(O):Tr_Gamma u=0} and solves the form with

    C_rho = det(DPsi_rho) DPsi_rho^-1 DPsi_rho^-T,
    J_rho = det(DPsi_rho),
    l_p(v) = <(partial_r-Lambda_R)p,Tr_Sigma_R v>.

Both the metric term and mass term vary. The right side is fixed because Psi is the identity near the outer sphere. In particular, the outer condition is exactly

    (partial_r-Lambda_R)U = (partial_r-Lambda_R)p,

with coefficient-one p. Setting that right side to zero would be wrong; the packet does not do so. Nor does it apply an outgoing condition to the total field itself.

The fixed form is a compact perturbation of the coercive Laplace-DtN comparison form. Compactness follows from H1 to L2 in the bounded truncated domain and the lower-order difference of the full Helmholtz and Laplace sphere maps. The kernel is zero: extend its sphere trace by the exact outgoing solution, use the imaginary Green identity to annihilate the far field, then Rellich and continuation in the connected own exterior. Fredholm index zero gives the fixed bounded inverse. No interior-eigenfrequency exclusion, shell spectral simplicity, or mode truncation enters.

Analyticity of determinant and matrix inverse in a small complex C1 ball gives the Neumann-series inverse with a radius determined by this fixed operator norm and chart. Complex parameters are used only to establish an analytic forward bound. For real parameters, the solution is exactly the pullback of the physical same-p field. The estimate is not uniform over arbitrary materials and supplies no shape-control inverse.

### 3.2 Both observation norms are bounded forward observations

On the fixed sphere, the scattered trace determines the far field by the stated complete Green representation. With the fundamental solution exp(ikr)/(4pi r), its far-field coefficient is the integral displayed in PROOF.md, lines 32–33; there is no additional 4pi in that coefficient. The exponential test functions and all their surface derivatives are bounded uniformly for zeta in K_sigma. This gives a bounded map from the scattered H1/2 trace into Y_sigma and hence a C1-parameter analytic observation map with the stated third-order Taylor remainder.

K_sigma is indeed compact: if zeta=x+iy, then |x|^2=1+|y|^2 and x.y=0. Since sigma>0, it also contains relative complex neighborhoods of the real unit sphere, sufficient for each fixed angular C^m estimate by Cauchy inequalities. This is a bound on the complete far field, not finitely many angular coefficients.

For fixed B, choose an outward offset Gamma_A' inside B and outside the support of the graph extension. A fixed real collar K of the *entire* B boundary remains positively separated from Gamma_A'. If |Im z|<=eta is smaller than this clearance, then

    Re[(z-y0).(z-y0)] = |Re z-y0|^2-|Im z|^2 > 0

for every source point y0 on Gamma_A'. The free outgoing kernel and its derivatives are holomorphic in a neighborhood of the compact observation set. Using the complete outgoing DtN on Gamma_A' bounds the observation by its H1/2 trace, which is controlled by the pulled H1 solution because the map is the identity there.

This representation is applied to outgoing variations, or to the scattered field after subtracting the fixed p. It does not turn the total U_A into an outgoing field. Thus the analytic Taylor estimate holds in

    ||v||_X = ||v^infinity||_Ysigma + sup_(K_eta^C)|v|.

Shrinking the real observation collar leaves complex neighborhoods of every B-wall point. Cauchy estimates control every fixed spatial derivative; composition with the fixed smooth B charts and the fixed real normal controls both value and normal C^m norms. No analyticity of B's boundary, inverse continuation inequality, or far-field-to-near-field estimate is needed.

### 3.3 Exact second jets and real acceleration

For the graph t h+t^2 g/2, twice differentiating the actual zero trace at moved points gives

    W|Gamma = -h q,
    Z|Gamma = -2h partial_nu W-h^2 partial_nu^2 U-gq.

The path uses the base normal; its acceleration is g nu. Since the entire original Dirichlet trace is zero, the boundary PDE gives partial_nu^2 U=-Hq with H=div_Gamma nu. Also W=-E_D(qh), so partial_nu W=-Lambda_D(qh). Hence

    Z|Gamma = 2h Lambda_D(qh)+Hh^2q-gq.

Substituting the real g in C2 yields exactly

    Z|Gamma = 2i h Im(bar(q)Lambda_D(qh))/bar(q).

The H sign, the sign of the exterior DtN term, and the factor two agree. Division is supported strictly inside a nonzero-q patch. Multiplication by h makes the acceleration extend smoothly by zero even though Lambda_D(qh) is globally supported. The proof neither divides at other zeros nor replaces the true normal response with an arbitrary complex input.

Normal and area changes have not been lost. The moved Dirichlet trace is differentiated in the specified material chart, and the exact pulled form contains the full Jacobian and inverse metric. There is no separate surface-Jacobian term to append to this pointwise zero-value trace formula. In the observation theorem B does not move, so its normal and surface charts remain fixed.

### 3.4 Complete outgoing DtN, including its imaginary part

For obstacle-outward normals, the exterior representation is w=D^+f-S^+Lambda^+f, so taking the exterior trace gives

    S^+ Lambda^+ = -I/2+K0^+.

The principal symbol of S^+ is 1/(2|xi|), and K0^+ has order -1 on a smooth two-dimensional surface. A parametrix therefore yields principal symbol -|xi| for Lambda^+. It does not require invertibility of S^+ at an interior resonance.

The incoming-outgoing differences of the layer kernels are smooth, since sin(k|x-y|)/|x-y| is smooth through the diagonal, including the needed normal derivatives. Applying the parametrix to the difference equation proves Lambda^+-Lambda^- smoothing. Real coefficients identify Lambda^- with the entrywise conjugate of Lambda^+.

Thus Lambda=L+iK, where L and K have real symmetric kernels by outgoing bilinear reciprocity, L has order one with principal symbol -|xi|, and K is smoothing. K is retained in the exact expressions. As a normalization check, the imaginary exterior Green identity gives

    Im integral_Gamma bar(z) Lambda z
       = k/(16pi^2) integral_S2 |T_D z|^2

for the packet's exp(ikr)T/(4pi r) normalization. This is consistent with a nonzero radiative imaginary part. The asymptotic argument makes its action on these supported noncritical oscillations rapidly small; it does not replace the physical DtN by its real principal symbol.

### 3.5 The commutator, weak limit, and i/4 coefficient

Write q=u+iv with u,v real. On real h the exact phase-perpendicular operator is

    A_q h = Im(bar(q)Lambda(qh)) = (C+R)h,
    C = M_u L M_v-M_v L M_u,
    R = M_u K M_u+M_v K M_v.

C is skew-adjoint in real L2(dS), and R is smoothing. With D=-i partial, cancellation of the order-one symbols leaves

    c_0 = i hat(xi).J,
    J = u grad v-v grad u.

For a real test b, exact transposition gives

    integral b h C h = (1/2) integral h [M_b,C]h.

The commutator has order -1 and principal symbol

    -|xi|^-1 grad b . (I-hat(xi) tensor hat(xi))J.

The sign follows directly from sigma([M_b,C])=i partial_x b . partial_xi c_0. Lower symbols of C enter only at order -2 after this commutator. The statement is invariant under the actual surface metric and measure; using half densities gives the same leading contraction.

The real cosine contains both phases. The order-minus-one oscillatory rule gives the even principal symbol at plus and minus dphi; the cross terms are nonstationary. The exact transposition and cosine average each contribute one half. The result is

    N integral b h_N A_q h_N
      = -(1/4) integral grad b . [a^2 |grad phi|^-1 P_perp J]
        + O_b(N^-1)
      = (1/4) integral b r + O_b(N^-1).

The same holds for complex tests by linearity, with uniform errors for test families bounded in the finitely many required seminorms. For b=1, the zero mean of the supported divergence is consistent with the exact radiative quadratic form above. No finite-N sideband has been declared to vanish.

Testing against the complete far-field Poisson kernel divided by bar(q), with a cutoff inside the nonzero patch, gives

    N Z_N^infinity = (i/2)T_D[r/bar(q)] + O_Ysigma(N^-1).

The kernels are smooth in the source-wall variable and uniformly smooth for the compact complex observation family. They may be obtained from the fixed physical forward inverse and reciprocity with complex test incidences. These incidences define a kernel; they do not change the incident wave of the moving physical material. The same reasoning holds for the complete outgoing field in X.

Repeated integration by parts gives ||W_N^infinity||_Ysigma=O(N^-L) for every fixed L, and separately ||W_N||_X=O(N^-L). Uniform kernel seminorms, rather than separate fixed-angle estimates, justify the supremum and the full tails. Finally, Taylor's factor 1/2 changes i/2 into the stated i/4.

### 3.6 Nonconstant phase is forced by the actual plane source

If q vanished on an open wall patch, the actual U would have zero value and normal Cauchy data there. Local zero extension across that smooth wall has no distributional value or normal jump, so it solves the constant-coefficient Helmholtz equation. Elliptic regularity and unique continuation make it zero near the patch and then throughout the connected own exterior. This contradicts U=p+O(1/|x|) at infinity.

If q had constant phase theta on a nonzero patch, Im(exp(-i theta)U) would instead have both zero Cauchy traces. The same argument would make it zero throughout the own exterior. Along the unbounded d ray, choose radii with kr-theta=pi/2 modulo 2pi. The rotated incident imaginary part is then one, while the scattered part tends to zero. This contradiction uses the coefficient-one plane source, not a generic outgoing solution.

Consequently q is nonzero on a small patch and J=|q|^2 grad(arg q) is nonzero at some point. Because the wall has dimension two, choose a noncritical dphi not parallel to J at that point. Then V0=|grad phi|^-1 P_perp J is nonzero there. A smooth supported real a may have value one at that point and a prescribed directional derivative, so 2V0.grad a+div V0 is nonzero there. This makes r=div(a^2V0) nonzero. The value-one condition is pointwise, not a requirement for a locally constant plateau.

The datum r/bar(q) is smooth, supported, and nonzero. Injectivity of the complete outgoing map, by Rellich and own-exterior continuation, makes its far field nonzero. These arguments use auxiliary Cauchy-zero extensions, not an evaluation of an unknown physical field inside an opponent's solid.

### 3.7 The nonlinear error and adaptive amplitude are actually compatible

For each fixed m, h_N has C^m norm O(N^m). The fixed order-one DtN maps H^(j+3) to H^(j+2), and on the two-dimensional compact wall H^(j+2) embeds into C^j. Applying the product rule term by term to h_N Lambda(qh_N)/q therefore gives O(N^(m+3)) for g_N in C^m. In particular,

    ||h_N||C1 <= C N,       ||g_N||C1 <= C N^4.

For rho=t h_N+t^2 g_N/2, the linear and quadratic Taylor terms are tW_N+t^2 Z_N/2. The remaining bilinear terms have sizes at most C|t|^3N^5 and C|t|^4N^8. The analytic third-order error is bounded by C(|t|N+|t|^2N^4)^3. Thus the displayed remainder (7.1) follows with constants independent of N and t within the fixed graph ball. If |t|N^3<=1, its size is at most C|t|^3N^5. The selected sequence eventually lies within both this condition and the original analytic ball.

For each positive integer N, qh_N is not identically zero: a is nonzero on an open set and phi is noncritical there, so cos(Nphi) cannot vanish on that open set. Complete far-field injectivity makes m_N>0. This also gives positivity for X, which contains the far-field norm.

For either of the two separately specified observation norms, set m_N equal to that norm of W_N, t_N=sqrt(Nm_N), and epsilon_N=m_N=t_N^2/N. Superalgebraic decay of m_N implies superalgebraic decay of t_N. The decisive estimates are

    ||t_N W_N||/epsilon_N = t_N -> 0,
    ||Rem(N,t_N)||/epsilon_N <= C t_N N^6 -> 0,
    (t_N^2/2)/epsilon_N = N/2.

Combining these with the whole-output second-jet limit proves C4 and C6, including their nonzero limits. This selection works without any lower decay bound on m_N. It is an exact existence construction defined by an exact forward norm; the packet does not claim a numerical certificate for computing those amplitudes.

For every fixed m,

    ||rho_N||C^m <= C_m(t_N N^m+t_N^2 N^(m+3)) -> 0.

This is convergence in each fixed smooth seminorm, with m-dependent constants. It is not a bound uniform in m. Importantly, an amplitude built from the Y_sigma norm alone does not supply the first displayed estimate in X; the fixed-B clause explicitly redefines m_N using X and therefore avoids that mistake.

### 3.8 Legal geometry, topology, and positive gap

The graph and acceleration are real and supported. For large N the C1 bound gives the ambient diffeomorphism, and C2 smallness retains the fixed local tubular margin. D_N is its image of D, so the material, full boundary, and own fluid are carried together. Connectedness and the relevant topology, including simple connectivity when initially present, are invariant under this ambient map.

In the nested case the collar can be chosen strictly inside B. The same ambient map is the identity near and outside B, maps A to A_N, and maps the original shell to the new shell. Thus shell connectedness and both materials' topological types are preserved. Uniform displacement tending to zero retains a positive gap (eventually, for example, at least half the original separation). There is no introduced shared wall or material connector.

All real points used for the B-wall observation, including the chosen nearby collar, belong to G_A and G_A_N. The holomorphic extension is an observation of an explicit outgoing representation; it is not a physical extension of U_B inside B.

### 3.9 Exact image distinction does not become a closure theorem

Suppose G_D=-T_D(qh) for a smooth real h. The difference of the corresponding outgoing fields has zero far field. Uniqueness in the connected exterior forces equality of their complete boundary traces:

    -qh = i r/(4bar(q)).

Multiplication by bar(q) on the supported patch equates the real function -|q|^2h to the purely imaginary function i r/4. Since r is nonzero, this is impossible. The argument proves C5 exactly as written.

It supplies no separation from the closure of the real first-derivative image in Y_sigma, and says nothing about the image of a two-wall derivative. The response normalization epsilon is much smaller than the geometric displacement scale. Indeed h_N has a uniform nonzero C0 lower bound for large N on a smaller part of the patch, while t_N g_N tends to zero in C0. Thus ||rho_N||C0 is at least a constant times t_N, and ||rho_N||C0/epsilon_N grows at least like a constant times N/t_N. This verifies the stated warning about geometry cost rather than a bounded control inverse.

### 3.10 The fixed-B full Cauchy pair is the actual same-p mismatch

For A strictly inside B, U_A and U_B are both physical in G_B. Their difference is outgoing, has trace f=U_A|Gamma_B, and therefore equals E_B[f] in G_B. With the same obstacle-outward B normal,

    partial_nuB U_A = q_B+Lambda_B f.

This identity does not continue U_B through its solid and does not impose a fictitious B zero wall on the A problem. For each large N it applies in the same way to U_A_N. Since B and q_B are fixed, convergence in X gives

    (U_A_N|B, partial_nuB U_A_N-q_B)
      = (f,Lambda_B f)
        +epsilon_N(V|B,partial_nuB V)+o(epsilon_N)

in every fixed C^m norm. Also V is outgoing in G_A, so on the B exterior its normal trace is Lambda_B of its value trace. Both components of the Cauchy observation are thus consistent with the true outgoing exterior problem.

If V|B vanished identically, outgoing B-exterior uniqueness would force V=0 outside B. That is an open subset of the connected G_A; unique continuation would force V=0 throughout G_A and hence contradict the nonzero trace r/bar(q_A) on A. Therefore the limiting value trace, and in particular the full Cauchy pair, is nonzero.

For a moving B, direct differentiation of U_A,t at x+t h_B nu_B gives

    -Tr_B E_A(q_A h_A)+h_B(q_B+Lambda_B f).

The extra term exists already at first order. It is not paid by the fixed-B theorem. There is no claimed same-scale simultaneous-wall residual formula beyond this explicitly stated limitation.

## 4. Comparison with the precisely read prior proofs

The comparison uses the supplied extracts, not the titles or historical dispositions of their original reports.

1. **C067 second-jet extract, all 189 lines.** Its original interval is reported as lines 7–195. The extract derives the exact straight-normal second jet, the full exterior DtN singularity and smoothing incoming/outgoing difference, and a nonconstant-phase argument from the same unit plane. Its density claim concerns the real linear span of first and second observations for a disjoint two-obstacle problem. The final passage explicitly distinguishes arbitrary real span coefficients from attainable quadratic signs and supplies no quantitative nonlinear correction. The algebraic constant-multiplier continuation step can be reconstructed from the displayed Cauchy data: an outgoing adjoint proportional to conjugate(U_*) on an open patch would agree by continuation throughout the connected exterior, contradicting its decay unless the multiplier were zero. No missing companion-file verdict is needed for the present comparison.

2. **C067 sign extract, all 268 lines.** Its original interval is reported as lines 7–274. It derives the entire stationary objective Hessian, including the nonnegative squared first-jet term. Its exact symmetrization and double-commutator remove the order-zero and subprincipal contributions to the leading order-minus-one term. Its real cosine calculation retains both phases, establishes conditional negative Hessian directions, and obtains actual descent only by fixing a large N first and then taking sufficiently small t. It explicitly disclaims a frequency-uniform step size, rate, inverse, or convergent iteration. Its variable phase-lock condition remains an obstruction. Those formulas and signs are genuine reuse here.

3. **C099 corrugation note, all 37 lines.** Its whole original interval is reported as lines 1–37. The flat auxiliary model produces a same-phase quadratic mean load, retains its sidebands, and exhibits the strong geometric cost. It expressly leaves curved complete-response phase transfer with nonlinear costs unpaid. It does not establish a physical bounded-obstacle theorem to which the current result could simply be attributed.

The old B in the disjoint-obstacle proof is an actual zero boundary in the physical forward problem; B in the current nested observation theorem is fixed observation geometry for U_A. Those roles cannot be identified. The current proof correctly reconstructs the own-exterior operator Lambda_A and the observation map instead of importing the old block operator unchanged.

**Increment judgment:** the additional assertion is a substantive, narrowly scoped response estimate relative to the conclusions of these precisely read proofs. Its added content is the uniform complete-output weak-limit transfer, an actual C1-neighborhood forward Taylor bound with polynomial frequency costs, their compatible source-based amplitude choice, and the separate complete fixed-B observation in X. The scalar fixed-N second-jet and conditional-descent conclusions alone do not establish this particular simultaneous N/t limit: an unspecified o_N(t^2) would not ensure an interval both large enough to dominate the small first response and small enough to pay the normalized remainder.

The additional estimate is assembled from standard analytic tools and reused phase/symbol mechanisms. It does not introduce a new controllability mechanism or discharge the old sign/cone obstruction. This judgment makes no world-first or corpus-wide novelty claim.

## 5. Four separate assessment axes

| Axis | Finding |
|---|---|
| Mathematical correctness | The complete scoped chain reconstructs with the declared connected own exterior, exact source, full outgoing operator, correct signs/constants, and the appropriate observation-specific amplitude. No carrying error or unsupported implication was found. |
| Increment over the precisely read old proofs | A scoped uniform nonlinear response estimate with a full fixed-B Cauchy extension. The underlying boundary jets, phase fact, principal-symbol argument, and scalar sign obstruction are reused. The quantitative compatibility of observation decay, Taylor error, and all fixed geometry seminorms is the added step. |
| Actual matching/state/range delta | No matched state, residual reduction, new matching range, or closure/range-surjectivity result. There is a proved local sequence of actual responses with a nonzero normalized limit outside the exact single-wall derivative image, and a corresponding fixed-B Cauchy expansion. The baseline mismatch (f,Lambda_B f) remains. |
| Original CB terminal contribution | No existence or exclusion theorem for the original two-zero-wall problem. Geometric admissibility is preserved, and the estimate supplies a possible response ingredient only. No target alignment, controllable cone, cumulative correction, equal-data endpoint, or terminal CB/SC conclusion follows. |

## 6. Errors, wording, and the remaining target boundary

**Carrying mathematical errors:** none identified in the complete declared scope.

**Noncarrying wording clarifications:**

- State the connectedness of D, Gamma, and G separately. The proof requires connected own exterior and its complete boundary; that requirement is already explicit in the dependency boundary and in the later three-condition reference. If “connected material” were instead intended as the only connectivity hypothesis, a cavity would require separate treatment and the present exterior uniqueness argument would not justify that broader theorem.
- “Decreases faster” is explicitly defined by O(N^-L). No monotonicity of m_N was proved or needed.
- The bump's value a=1 in the nonvanishing construction is prescribed at the selected point; its directional derivative there may be nonzero. It need not have a plateau or be bounded above by one.
- The outgoing representation in the X argument concerns variations or scattered fields. The total field continues to contain the original incident plane.
- Geometry and analytic constants depend on the fixed base material, k, sigma, patch, and, for X, the fixed B and its clearance. No uniform bound for a family approaching contact is established.

These are readings and precision notes, not carrying repairs. If any future edit changes the actual hypotheses or the norm/amplitude choice, it requires a new byte binding and assessment.

The **single first open arrow toward the original two-wall objective** is: this specific generated Cauchy response must be converted into a target-aligned correction of the actual complete two-wall mismatch with controlled nonlinear error. The current theorem does not assert that arrow. The squared real amplitude fixes a cone structure, negating h does not negate its quadratic response, and the moving-B source term prevents treating the fixed observation estimate as an arbitrary simultaneous-wall correction.

## 7. Reproducibility and review status

READ_SCOPE.json records each actual bounded content interval and its successful tool-output chunk. INPUT_BINDING.json records the independently computed SHA256, byte count, line count, and frozen-manifest comparison for every input. EXPOSURE.json records the allowed and excluded exposures. LOCAL_TOOL_ERRORS.json separates the harmless initial path-table display truncation from mathematical findings; no tool execution failed. INITIAL_REPORT_BINDING.json binds the report and review records after writing. The frozen initial report is to remain unchanged; any later response belongs in a separate addendum.

To reproduce the byte check, run Get-FileHash -Algorithm SHA256 on exactly the paths in INPUT_BINDING.json and compare their byte counts and hashes with FROZEN_BINDING.json. To reproduce the mathematics, use the equations in sections 3.1–3.10 in that order, with the same base domain and observation norm; no numerical experiment is required. The original historical file hashes have not been independently revalidated and must not be represented as such.

No indispensable missing original proposition was found. **Pending request to M: NONE.** No other reviewer was contacted. No descendant or service request is pending. This initial review is complete; parent-side waiting/closure and any later service submission remain separate actions.
