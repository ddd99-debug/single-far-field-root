# R1 INITIAL_REPORT — independent reconstruction of T030/candidate002

## Review finding and exact object

R1's bounded independent reconstruction finds the four submitted conclusions correct under the printed hypotheses. No carrying mathematical error, omitted case, or unsupported implication was found in the frozen candidate or the used C033 module. No repair or added hypothesis is required by this review.

**Terminal verdict: PROVED**, scoped only to the conditional theorem in candidate002/STATEMENT.md, conclusions 1–4. This records this nonauthor's informal mathematical assessment. It is not fresh-service acceptance, a Lean claim, a root promotion, a physical counterpair, or a solution of CB/SC.

The validation object is `results/c018_topology/T030/candidate002/` in the generation workspace. Its exact principal hashes are:

- STATEMENT.md: `a28018696e7da1ae6df100d48ce8cfb863ac122b6d2e72f76a23157c09f8bf6b`
- PROOF.md: `61ccb38fbad8984ea548c3054be6674954f89b387d3bdb30a861a2d8e0796738`
- dependencies/C033_COMPLETE.md: `afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c`

All twelve file hashes and byte counts listed in FROZEN_BINDING.json agree with the actual packet files. FROZEN_BINDING.json itself hashes to `9e8c17d3665b0025832d2a9f7914aa4912d325753c252a1d53b51b2a6a664672`. SHA checks are byte checks, not semantic reading or proof verification. The accompanying HASH_AND_READ_BINDING.json records both separately, with complete line intervals and tool-output provenance. None of the successful content displays was truncated.

This report was written before exposure to any other current reviewer report, any T030 author material outside this exact frozen packet, any root opinion, the main RESULT, or a verifier verdict. Historical author/status labels present inside the expressly supplied sources were seen and are disclosed in EXPOSURE.md; none was used as a mathematical premise. Original files named by SOURCE_BINDING.json were not opened: this review verifies the staged copies against the supplied hashes, not a second live source-to-copy comparison.

Role: R1, NONAUTHOR; M alone leads. RH_MODE=AUDIT_RH. Allowed history: this request, the frozen candidate, and its supplied dependency/prior copies. Requested model settings were gpt-6-astra, reasoning_effort=max, fork_context=false. Effective backend is UNKNOWN; no backend test or configuration operation was attempted. No descendants or service requests were issued.

## Hypotheses retained and per-conclusion assessment

The theorem assumes fixed real k>0, fixed d in S2, and the same coefficient-one plane p(x)=exp(ik d.x). Each D_j is a nonempty bounded one-sided C-infinity open material in R3; D_j, its entire boundary Gamma_j, and its own complete exterior G_j are connected. Each U_j=p+s_j is the actual sound-soft field on its own G_j, with zero trace on every own wall and with only s_j outgoing. The materials are distinct, but their full complex far fields agree for this one fixed incident plane. W_j is the H1loc extension by zero into its own material, V=W1-W2, S=supp(V), and q_j=partial_nu_j U_j for the normal into its own fluid.

No simplicity, genus, nesting, smallness, analytic wall, transverse-contact, finite-intersection, additional incidence, or freely selected source hypothesis was used.

| Submitted conclusion | Assessment | Carrying reason |
|---|---|---|
| 1. Gamma1 union Gamma2 is contained in S | Correct | Local silence forces local wall coincidence; opposite material sides contradict actual-field nontriviality, while equal sides supply an equality component J and the clopen propagation argument. |
| 2. S is nonempty, compact, connected | Correct | Conclusion 1 gives nonemptiness; full far-field equality gives compactness; a binary separation assigns each connected whole wall to one side and contradicts either homogeneous compact continuation or complete actual single-source non-scattering. |
| 3. No open relative-normal silence on any same-side common patch, including a hidden patch | Correct | Zero relative source plus zero value on the common material side makes V homogeneous and zero across a local ball, contrary to conclusion 1. |
| 4. A real smooth compact multiplier with exactly zero commutator is one constant on S | Correct | A real weighted-energy identity gives grad chi=0 on S; path-connected smooth walls give constants b_j, and the complete actual single-source contradiction forces b1=b2 and chi V=bV. |

These are necessary restrictions on a hypothetical actual pair. They do not exhibit any such pair, exclude a newly specified geometric region, identify supp(LV), establish connected int(S), supply a positive bridge width, or control an approximate correction.

## Independent reconstruction of the carrying local module

### Signed frequency identities

I read all 150 lines of C033_COMPLETE.md and reconstructed its finite-order Lemma 1 and tangent-sheet Lemma A, not its historical labels. The following computation expands identities already printed in that module; it is not a replacement argument.

Use the harmonic epigraph Omega={x_n>f(x')}, f(0)=0, Df(0)=0, with ||D2 f||<=M. Let v be real, smooth to the graph, harmonic on its true side, zero on the graph, and nonzero on every interior open subset. For a fixed center y, set X=x-y, w=s2-|X|2, and integrate over Omega intersect B_s(y). The source's definitions are H=int v2 w, I=int |grad v|2 w2, J=int (X.grad v)2 w.

The graph term in int div(v grad v w2) vanishes because v=0; the sphere term vanishes by its weight. Since grad w=-2X, this gives

    I = 4 int v (X.grad v) w.

Likewise int div(X v2 w)=0 gives

    0 = (n+2)H + I/2 - 2s2 int v2,
    H' = 2s int v2,
    sH' = (n+2)H + I/2.

For R=|grad v|2 X-2(X.grad v)grad v, direct differentiation gives div R=(n-2)|grad v|2. The outward graph normal is the normal of the fluid epigraph, not the material normal. Because grad v=(partial_nu v)nu on its zero graph,

    R.nu = -(X.nu)|grad v|2.

Writing B=int_graph (X.nu)|grad v|2 w2, integration of div(R w2) yields

    -B = (n+2)I - sI' + 8J,
    sI' = (n+2)I + 8J + B.

Thus the printed **plus** sign of B is correct. The spherical weighted flux is zero. Transverse radii and absolute continuity justify the integrated identities without imposing a regularity assumption on the intersection of every sphere with the graph.

For N=I/H, the two identities imply

    N' = B/(sH) + 8J/(sH) - N2/(2s).

Cauchy–Schwarz in I=4 int v(X.grad v)w gives I2<=16HJ. Therefore B>=0 implies N'>=0 and log H is convex as a function of log s. H>0 follows from the nonzero harmonic solution on the nonempty true-side ball, not a normalization or a uniform lower bound.

### Moving center, sign range, and weight comparisons

For each small r use a=Ar2 and y=a e_n, with A>M+1. The center remains fixed while the radius s is differentiated. On the graph,

    (x-y).nu = (x'.Df(x')-f(x')+a)/sqrt(1+|Df|2).

Here

    x'.Df(x')-f(x')
      = int_0^1 t x'^T D2f(t x') x' dt,

so its absolute value is at most M|x'|2/2. A graph point in B_(r-a)(y) lies in B_r(0). The displayed numerator is therefore at least (A-M/2)r2, and in particular is nonnegative, throughout the radius range used. All small balls can be kept in a single wall chart. No derivative of the moving center was silently included in a fixed-center identity.

With G(r)=int_Omega v2(r2-|x|2)_+, the triangle inequality gives the pointwise comparison

    (s2-|x-y|2)_+ <= ((s+a)2-|x|2)_+.

The reverse-center comparison is the same inequality with the centers exchanged. In particular, for s1=r/4-a, s2=r/2+a, s3=r-a, all positive and ordered when Ar is sufficiently small,

    H_y(s1)<=G(r/4),
    H_y(s2)>=G(r/2),
    H_y(s3)<=G(r).

These inequality directions are important: the first ratio H(s2)/H(s1) bounds G(r/2)/G(r/4) from below, whereas H(s3)/H(s2) bounds G(r)/G(r/2) from above. Inserting them into the fixed-center log-convexity inequality gives exactly the printed inequality

    log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)],

where L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] / log[(1-epsilon)/(1/2+epsilon)]. Its denominator is positive on a sufficiently small fixed interval, L(0)=1, and L is smooth there, so L(epsilon)<=1+C epsilon.

### Dyadic lower bound and harmonic lift

For r_j=2^(-j)r0 and F_j=log[G(r_j)/G(r_(j+1))], the comparison gives

    F_(j+1) <= (1+CA r_j) F_j.

The finite sum of r_j makes the product bounded, hence F_j<=C_*<infinity. It follows that G(r_j)>=G(r0)exp(-j C_*). Monotonicity of G interpolates a finite-power lower bound for all small radii. Infinite-order vanishing, together with smooth true-side boundary jets (or their permitted smooth extension), instead gives G(r)<=C_N r^(2N+n+2) for every N. Taking N larger than the fixed lower-bound exponent is a contradiction. This is a qualitative finite order at each point; no uniform order or quantitative geometry estimate is inferred.

For Helmholtz u in dimension three, v(x,t)=exp(kt)u(x) satisfies Delta_(x,t)v=0 because Delta_x u=-k2u. Its boundary is the same graph with the extra tangential variable t, independent of that variable, and has the required Hessian bound. Smoothness and zero boundary trace are preserved. A nonzero real solution is nonzero on every interior open subset by interior analyticity and connectedness. Infinite vanishing of u would imply infinite vanishing of v. The four-dimensional harmonic argument thus applies with the sign of the Helmholtz potential correctly cancelled.

### No tangent secondary zero sheet

For the two tangent graphs f,g and an open accumulating set A on which g>f, the integral

    F(s)=int_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau

is smooth on a full disk. On A, the entire intervening segment belongs to the closure of the genuine solution side and its interior is genuine fluid. The two zero endpoint values imply F=0 on A. Every derivative is zero on that open set, so continuity sends every jet to zero at its accumulation point. This does not require a cone, a thickness bound, or an analytic graph.

Let P_m be the first nonzero boundary Taylor polynomial furnished by finite order. The true-side PDE implies Delta P_m=0; the zero graph trace implies P_m(s,0)=0. Because f,g=O(|s|2), the degree m-1 term of F is partial_z P_m(s,0). Flatness makes it zero. For P=sum z^a p_a(s), p0=p1=0 and harmonicity give (a+2)(a+1)p_(a+2)=-Delta_s p_a, forcing all coefficients to vanish. This contradicts the choice of P_m. The smooth extension only names jets; it is not assumed to solve the physical PDE in the material.

## Known-equality-component propagation and whole walls

Candidate PROOF.md lines 44–52 take an actual connected component J of G1 intersect G2 where equality has already been established. This conditional choice is essential and is respected throughout.

The set C_J of same-side coincident wall points with a collar in J is relatively open. For x_n in C_J tending to x on Gamma1, compactness puts x on Gamma2 and normal continuity gives equal normals. In a single two-graph chart the region above max(f1,f2) and below a fixed common top is connected. It meets a nearby x_n collar, so the entire region belongs to that same J, even when J is bounded.

If the positive graph difference accumulates at x, equality in this top region and the upper wall's zero trace place a second zero sheet of the lower obstacle's actual field on its true fluid side. The tangent-sheet lemma, applied to Re U of that obstacle, rules this out. The other sign is handled by the other actual field. Re U is nonzero on every true-side open chart: otherwise continuation in connected own G_j would contradict Re U_j((2pi N/k)d)=1+O(1/N). Thus both possible sign sets are covered without evaluating an actual field through its solid. Absence of either accumulating sign makes the graphs equal near x and retains their collar in J. C_J is closed.

Connected Gamma1 now gives C_J=Gamma1. Local coincidence makes Gamma1 open in Gamma2, compactness makes it closed, and connected Gamma2 makes the boundaries identical with the same inward side. Each connected material is an open and relatively closed component of the complement of its complete boundary. A common inward collar identifies the two components, giving D1=D2. This last step does not presume a ball topology.

To check conclusion 1, assume V=0 in a ball around x in Gamma1. The independently reconstructed signed source equation is

    LV=q1 delta_Gamma1-q2 delta_Gamma2.

If a nearby point of Gamma1 were outside Gamma2, a smaller patch would carry only q1 and LV=0 would force q1 to vanish on that open patch. This is impossible: extending the actual U1 by zero across an own-wall patch with both zero Cauchy data makes a homogeneous distribution locally, and continuation in connected own G1 contradicts the unit plane at infinity. Hence Gamma1 is locally included in Gamma2; embedded equal-dimensional smooth charts make the surfaces locally equal.

There are exactly two local material-side choices. Opposite sides would make V equal to U1 on an open part of its true G1 inside D2, contradicting U1's nontriviality. Equal sides make V=U1-U2 on a common fluid collar. Its zero value establishes equality in the component J containing that collar. The preceding propagation contradicts distinctness. Exchanging the indices proves the complete whole-wall inclusion.

For conclusion 3, on a same-side common patch V is zero in the common material and LV=(q1-q2)delta_patch locally. If this relative density were zero on an open subpatch, V would be homogeneous on a smaller whole ball and zero on its material half. Elliptic regularity and unique continuation would give V=0 throughout that ball, contradicting conclusion 1. A hidden J requires no additional far-field continuation. On an opposite-side patch there is no open common material half on which V is zero, so this argument does not cover it; the printed exclusion from conclusion 3 is correct.

## Global source, support, and localization checks

### Exact sources and all outgoing modes

For the zero extension W_j, integration by parts on G_j uses its inner-domain outward normal -nu_j. The zero value trace leaves +q_j against the test function. This verifies LW_j=q_j delta_Gamma_j, with no double-layer or artificial-interface source. The field is H1loc because it is smooth from its own side with zero trace. No homogeneous continuation through material is asserted.

Outside a containing sphere, the outgoing difference has all spherical coefficients a_lm h_l^(1)(kr). Under the packet's 1/(4pi r) convention the far coefficient is 4pi(-i)^(l+1)a_lm/k. Equality of the complete complex far fields annihilates every coefficient. Interior continuation yields equality exactly on E, the unbounded common-fluid component. Thus V is compactly supported; bounded common-fluid components are retained, not erased. The compact H1loc function is an H1 function globally, and the zero extensions are continuous across their own walls.

The other needed uniqueness fact is for a globally homogeneous H1loc field outgoing outside a ball. Elliptic regularity makes it smooth everywhere. Smoothness at the origin leaves j_l in each interior radial coefficient; outgoingness leaves h_l^(1) outside. Equality of value and radial derivative has nonzero Wronskian for each real positive radius, so every coefficient is zero. This retains all angular modes and does not assume an interior Dirichlet inverse or avoid a resonant radius by assertion.

### Connected support

A disconnection of compact S gives a binary separation into nonempty relatively clopen compact pieces S_A,S_B, hence positive distance between those two pieces. The proof does not select an arbitrary isolated component from a potentially accumulating family. A real compact smooth chi equal to one near S_A and zero near S_B has all derivatives zero near S. Therefore

    L(chi V)=chi LV,
    L((1-chi)V)=(1-chi)LV.

Both pieces of V are nonzero compact H1 functions, because each assigned support piece contains support points. Conclusion 1 and the connectedness of each entire Gamma_j put each wall wholly on one side of the separation. If both walls lie on the same side, the other compact piece is globally homogeneous and is zero by continuation, a contradiction.

Otherwise one nonzero compact piece V_A has LV_A=q1 delta_Gamma1. The globally defined mathematical sigma1=W1-p is H1loc, has exactly that complete source, and is the actual outgoing s1 only in G1; its value -p inside D1 is an analytical extension. V_A-sigma1 is homogeneous on all of R3 and outgoing outside a ball. All-mode uniqueness gives V_A=sigma1. Compactness then gives s1=0 near infinity, and continuation in connected own G1 gives s1=0 everywhere there. The actual sound-soft trace would force p=0 on Gamma1, impossible for the coefficient-one plane. This proves conclusion 2 without substituting a partial wall source, deleting background material, or modifying geometry.

### Real zero-commutator localization

For real smooth compact chi, the exact product rule gives an L2 compact function

    C_chi=2 grad chi.grad V+(Delta chi)V.

The distributional assumption says this function is zero. Since V is compact H1, rho=|V|2 is W1,1 and

    div(rho grad chi)=Re(conj(V) C_chi)=0.

This identity is valid weakly: grad rho=2Re(conj(V)grad V) is L1. Testing against chi gives

    int |V|2 |grad chi|2=0.

The use of a **real** chi is exactly what makes this the nonnegative weighted energy. Continuity gives grad chi=0 on the nonzero set of V and then on its closure S. There is no inference that every smooth function with zero gradient on an arbitrary connected compact set is automatically constant.

Instead each connected smooth original wall is path connected, lies in S, and carries a constant b_j. Source multiplication gives

    L(chi V)=b1 q1 delta_Gamma1-b2 q2 delta_Gamma2,
    L((chi-b1)V)=(b1-b2)q2 delta_Gamma2.

If b1 differed from b2, division by that nonzero scalar would produce a compact field with the complete actual source q2 delta_Gamma2. The same sigma2 comparison just checked is impossible. Thus b1=b2=b. The compact remainder (chi-b)V is homogeneous and zero. Continuity then extends chi=b from {V!=0} to all S. The argument uses both complete actual sources and is valid for complex V; it does not assert a complex-multiplier analogue or an approximate estimate.

## Exact relation to supplied predecessors

Full reading of a historical file is not a blanket reacceptance of every historical result in it. The following is the targeted comparison relevant to the current candidate. No prior acceptance is carried forward.

| Supplied predecessor | Exact content relevant here | Relation to candidate002 |
|---|---|---|
| C033_COMPLETE.md, lines 31–119; exposed statements at 7–13 and propagation at 121–133 | Complete signed-frequency finite-boundary-order proof, tangent-sheet proof, and exposed shared-component propagation | The local engine is old and is used with its actual assumptions. The known-J argument is a scoped application of it. No new local PDE mechanism is demonstrated. |
| C097_E_STATEMENT.md, lines 3–7; C097_E_PROOF.md, lines 39–71 | Same-side common patch with collar in the unbounded component; both graph signs and accessible common upper region are checked | The old statement explicitly excludes a merely hidden patch. The current proof derives equality within the chosen hidden J locally before using the same propagation idea. It does not infer equality there from the far field. C097's GL86 citation is not imported into the current proof. |
| C084_R3_STATEMENT.md, lines 5–30; C084_R3_PROOF.md, lines 43–67 and 91–125 | Filled-K component recombination, exact cutoffs retaining complete sources, nonempty-hybrid/unit-plane argument, and hidden-fluid bookkeeping | The cutoff and actual non-scattering mechanism are old. With connected original materials the old nonempty-hybrid conclusion already forces filled K to be connected: if its two possible material-bearing components were separate, opposite selections would create an empty hybrid. Current S is a smaller and different object, and whole-wall inclusion is the bridge used to apply the source cutoff to S. No new physical hybrid is constructed. |
| C088_R2_PROOF.md, lines 154–164 and 195–202; C088_HIDDEN_DEFECT.md, lines 124–144 | Actual substitution recovers the original matching condition; hidden-only free densities fail the complete actual-normal return; common background sources cannot be deleted | Candidate002 correctly keeps actual q_j and all hidden components. It uses the same whole-source/nonzero-plane obstruction only where a complete original source has been isolated. It neither eliminates the entire annihilator nor obtains independent control of physical normals. |

The candidate's characterization as a scoped whole-wall/support refinement of the old finite-order/common-patch and actual-source cutoff mechanisms is supported by these selected comparisons. Conclusion 4 is not printed as a theorem in the supplied predecessors; its added step is the elementary real weighted-energy identity followed by the existing complete-source mechanism. This observation establishes no worldwide or whole-corpus priority claim.

In particular S subset K follows from exterior equality. If a hypothetical pair has an open material intersection, that intersection lies in K and outside S. This explains conditional strictness of the objects; it does not demonstrate existence of any actual distinct same-data pair. The phrase “can be a proper subset” in DEPENDENCIES.md should be read in that conditional structural sense.

## Error status, range gain, and terminal use

**Mathematical errors:** none found in the submitted carrying argument. There is no first unsupported implication within conclusions 1–4, and this review supplies no replacement proof or mathematical repair.

**Scope or wording:** no scope defect requiring repair was found. “PROVED” here applies only to the frozen conditional theorem. The packet itself correctly disclaims actual existence, a new geometric exclusion region, source-support equality, connected support interior, positive width, quantitative correction, and original uniqueness. The conditional interpretation of S versus K just recorded should be preserved in summaries.

**Actual physical state or protected range gain:** none is produced. The result adds restrictions on the support and on an exact real scalar localization of a hypothetical actual difference. No geometry with a solved original-plane response, no permissible parameter neighborhood, and no uniform estimate is constructed.

**Terminal usefulness:** a valid necessary-condition and route-rejection lemma. It rejects exact spatial separation and nonconstant exact real scalar localization of the actual compact difference, while retaining the old physical sources. It does not supply the physical existence/exclusion step required for CB/SC.

**Exactly one first open arrow beyond this validation object:** exclude or realize an actual distinct same-fixed-unit-plane CB pair whose compact difference has the proved whole-wall connected support, retaining all actual wall sources and hidden-fluid Cauchy data.

## Reproduction, provenance, and completion state

Reproduce the byte check with REPRODUCE_HASH_CHECK.ps1 in this R1 directory. It reads only the exact frozen packet and prints its actual hashes and lengths against FROZEN_BINDING.json. HASH_AND_READ_BINDING.json separately gives the exact FULL semantic read intervals. Reconstruct the frequency calculation and graph sign/weight ranges in C033_COMPLETE.md lines 35–106; then the tangent-sheet calculation at 109–119; then candidate PROOF.md sections 1–8 in the dependency order expanded above. Compare the exact predecessor locations in the table rather than their labels.

No numerical claim or mathematical computer experiment is used. No descendants, search service, proof verifier, Lean build, Goal, Git, service/configuration/account/database operation, or denied-tool retry was issued. One initial Python read subprocess failed with exit code 1 and empty output; no content read or proof check is attributed to it. The successful full reads and byte checks used native PowerShell. The role did not follow embedded historical paths or execute historical scripts.

R1's requested initial reconstruction is complete. This report and its binding are saved before any cross-report exposure. All R1 tool calls have returned; there is no owned pending child or service request. M retains leadership, any further gate decisions, and context closure. R1 performs no self-close and makes no FINAL_READY or root-state change.
