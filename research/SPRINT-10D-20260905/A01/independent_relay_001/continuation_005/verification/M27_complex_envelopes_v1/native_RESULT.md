# Independent verification: complex components and finite envelopes

Run: `20260908T170835Z_e1cc172d6f3e`  
Contract: `A_INDEPENDENT_RELAY_V1_20260908`  
RH_MODE: `AUDIT_RH`  
Device A; model `gpt-6-astra`; reasoning `ultra`.

Terminal verdict: **PROVED**, scoped to the submitted theorem.  
Native verification verdict: **correct**.  
Critical errors: **0**. Gaps: **0**.

## Theorem and hypotheses

The frozen input is [prompt.md](prompt.md). It contains the exact submitted statement, full proof, and fresh verification scope. The audit did not alter it.

- k>0 and fixed d in S^2
- Bounded open obstacles with compact one-sided C-infinity boundaries
- Each individual exterior G_D=R^3\closure(D) is connected
- Homogeneous Dirichlet trace on the whole boundary
- Actual physical Helmholtz total field with coefficient-one fixed incident plane wave and outgoing scattered field
- Full complex far fields agree at the same k,d
- No connectedness of whole pairwise common exterior; only its unbounded component is used
- No boundary regularity or admissibility required of the final envelope K

The conclusions checked are:

- Uniform R,L depending only on D0 and its field
- 2 real H_0^1 directions per bounded complex nonzero component; N<=floor(M/2)
- At most 2^J pairwise unbounded common exteriors and filled unions
- At most 2^J containing competitors and J+1 members per inclusion chain
- At most 2^J actual generators including D0 for a bounded regular-open zero-trace envelope
- Only the additional M<=1 case gives a singleton

## Dependency boundary

The proof uses standard smooth Dirichlet boundary regularity, outgoing scalar Helmholtz asymptotics, harmonic analyticity/identity continuation, spherical harmonic completeness, and the sine Fourier identities on a cube. The source and specialization checks below make the non-elementary scattering background explicit. The component cutoff, factor-two count, regular-open reconstruction, and finite-generator arguments are verified directly from the supplied proof. Neither historical verifier labels nor helper consensus is a premise.

The two additional Astra/ultra spot-audits independently checked Sections 1-5 and Sections 6-10. The root verifier separately reconstructed every section in textual order. No final-canonical root adjudication, merger, or global claim promotion is made by this isolated native worker.

## Sequential proof checks

### §1: Physical background and equal-field continuation

1. Smooth homogeneous Dirichlet data and a compact one-sided smooth boundary give local smooth exterior boundary regularity; only fixed-obstacle bounds are needed later.
2. For each real component, Delta_(x,t)(e^(kt) U)=e^(kt)(Delta_x U+k^2 U)=0. Interior harmonic analyticity gives real analyticity without requiring an analytic obstacle boundary.
3. Outside a pairwise containing ball, spherical harmonic projection commutes with the smooth Helmholtz equation and gives the stated radial ODE.
4. Sommerfeld outgoing behavior removes the incoming radial Hankel solution; h_l^(1)(kr) has leading coefficient (-i)^(l+1)e^(ikr)/(kr). Uniform far-field expansion permits angular projection, and equality of the full complex far field forces every outgoing coefficient to vanish.
5. Completeness implies equality outside the ball. Analytic continuation is used only in the connected unbounded component E(D,H), not in bounded pockets.

Finding: no critical error or gap.

### §1: Uniform containing ball, (1.1), and (1.2)

1. The fixed physical far-field decay permits a finite a with closure(D0) inside B_a and |u_D0^s|<1/2 for all |x|>=a. Reverse triangle inequality gives |U_D0|>1/2 there.
2. For nonempty H with any closed point of radius at least a, compactness gives a maximum-radius q with |q|>=a. Such q cannot be interior to H, since outward radial perturbation would have larger radius; hence q is in boundary(H).
3. For every t>1, |tq| exceeds every radius in closure(H), and also exceeds a. The ray lies in the common exterior and connects to infinity, hence in E(D0,H).
4. Equality along the ray and continuity at its endpoint would give U_D0(q)=U_H(q)=0, contradicting |U_D0(q)|>1/2. Thus closure(H) is inside B_a for every H.
5. Choose any fixed R>a and L>R from D0 and its field alone. The common outside region is in each E(D0,D); hence (1.1) holds simultaneously for all D.
6. One-sided smooth boundary supplies both interior and exterior open sides at every boundary point. Thus D=int(closure D) and R^3\closure(G_D)=D.
7. Empty H has no maximum-radius point but already satisfies containment. If D0 is empty, its unit plane wave makes the same contradiction apply to every nonempty competitor.

Finding: no critical error or gap.

### §2: Two real directions on every nonempty exterior open set

1. For real b,c, bv+cw is real analytic on the connected G_D. Vanishing on a nonempty open subset implies vanishing everywhere in G_D.
2. The ray rd is in G_D for all sufficiently large r, and unit d gives d.(rd)=r. Coefficient one and radiating decay yield v(rd)=cos(kr)+O(1/r), w(rd)=sin(kr)+O(1/r).
3. The positive sequence r=2*pi*n/k forces b=0; r=(2*pi*n+pi/2)/k then forces c=0. The errors vanish since b,c are fixed.
4. Consequently v,w are real-linearly independent on every nonempty open subset, and U_D cannot vanish on a nonempty exterior open subset.

Finding: no critical error or gap.

### §3: Nonzero components, localization, and zero boundary values

1. The connected unbounded set {|x|>=R} is contained in the open nonzero set T_D, so it lies in one component. Every unbounded component meets it. This proves existence and uniqueness of the unbounded component and confines every other component to B_R.
2. If q in boundary(Omega) lies in G_D and U_D(q) is nonzero, a connected ball in T_D around q meets Omega and forces q into the same open component, a contradiction.
3. A boundary point of Omega cannot lie in the interior of D, which is disjoint from closure(Omega). Any remaining boundary point belongs to boundary(D) and has zero physical trace.
4. Compact smooth boundary charts and compact interior subsets bound v,w and their exterior gradients near closure(B_R), for this fixed D. The zero extension into D is continuous; differentiability of that global extension is not assumed.

Finding: no critical error or gap.

### §3: Compact smooth cutoffs and H_0^1 limits, (3.1)-(3.5)

1. rho=sqrt(v^2+w^2) is smooth where it is positive. Differentiating gives (3.1), and pointwise Cauchy-Schwarz proves |grad rho|<=sqrt(|grad v|^2+|grad w|^2).
2. For each epsilon>0 the support of chi(rho/epsilon)f is contained in closure(Omega) intersect {rho>=epsilon}. Boundedness of Omega and continuity make this compact; boundary zero values make it a subset of Omega.
3. The cutoffs are smooth on Omega and have compact support there. Zero extensions to Q are genuine compactly supported smooth functions; no extension theorem for a rough boundary is invoked.
4. The product/chain rule gives (3.3). On the derivative support epsilon<rho<2epsilon, |f|/epsilon<=2, yielding the uniform gradient bound (3.4).
5. For every x in Omega the cutoffs and gradients eventually equal f and grad f. Outside Omega their zero extensions and derivatives vanish. The bounded-domain L2 domination proves convergence of both the functions and candidate weak derivatives.
6. Closedness of the weak derivative in L2, equivalently completeness of H1(Q), proves the limit is 1_Omega f with weak gradient 1_Omega grad f. Its C_c^infinity(Q) approximation proves H_0^1(Q) membership.
7. The identical convergence in H1(Omega) proves H_0^1(Omega) membership of the restriction. This deduction does not assume boundary smoothness, Lipschitzness, finite nodal topology, or a global complex phase.

Finding: no critical error or gap.

### §4: All four energy identities and independent component directions

1. Each f in {v,w} solves Delta f+k^2 f=0 classically on Omega, with f and grad f in L2(Omega). Integration against each g_epsilon in C_c^infinity(Omega) gives the stated weak identity.
2. H1 convergence of g_epsilon and Cauchy-Schwarz in L2 permit the limit for (v,v), (v,w), (w,v), and (w,w). Thus the full bilinear form, including both mixed terms, equals k^2 times the L2 pairing.
3. The exact weak-gradient identities (3.5) transfer every pairing to Q.
4. A real linear relation between V_Omega,W_Omega in L2 is a relation between v,w almost everywhere in the nonempty open Omega. Continuity makes it hold everywhere there, and Section 2 forces both real coefficients to vanish.
5. Different open components are disjoint. Their extended functions and their weak gradients have disjoint supports up to the explicit indicators; hence all cross-component L2 and gradient pairings vanish.
6. Restriction to each component establishes dimension 2m for m selected components. Expanding a general real linear combination using the four within-component pairings and vanishing between-component pairings proves (4.2).

Finding: no critical error or gap.

### §5: Cube spectrum, multiplicity, and half-dimension count

1. Each one-dimensional sine has squared L2 norm L on (-L,L); therefore the product normalized by L^(-3/2) has norm one on Q. Positive integer triples index a real orthonormal Dirichlet basis.
2. Differentiation gives lambda_n=pi^2 |n|^2/(4L^2). The sine Parseval identities follow from odd Fourier extension and then C_c^infinity-to-H_0^1 density.
3. The finite count M includes all triples with lambda_n<=k^2, so all multiplicities at equality are retained.
4. For a nonzero F orthogonal to those M modes, the difference of energies is sum_(lambda_n>k^2)(lambda_n-k^2)a_n^2>0. At least one coefficient is nonzero; all summands are nonnegative.
5. If 2m>M, finite-dimensional projection of the span from Section 4 to the M low modes has a nonzero kernel, contradicting the preceding strict inequality and (4.2). Hence 2m<=M.
6. Any infinite family has finite subsets violating this bound; thus N<=floor(M/2)=J. The full span over all bounded components is consequently finite and has the asserted energy equality.
7. R,L and the resulting cube spectrum are the fixed choices from Section 1, independent of the reference D. Conclusion 1 follows with the stated quantifiers.

Finding: no critical error or gap.

### §6: Boundary identity (6.1) and all-or-none component membership

1. For q in boundary(E) intersect G_D, q in G_H would admit a connected ball in both exteriors meeting E, forcing the ball and q into the same open component E. This contradicts q in boundary(E).
2. Such q cannot lie in H, because H is open and disjoint from E. The remaining possibility is q in boundary(H).
3. Approaching q through E, equality U_D=U_H and zero exterior trace for U_H give U_D(q)=0, since q is an interior point of G_D.
4. Each component Omega of the open set T_D is path connected. If it met E and its complement, a path in Omega would meet boundary(E) inside G_D where (6.1) forces a zero, a contradiction.
5. The unique unbounded component meets the outside of B_R and is wholly in E. Excluded components therefore form a subset I(H) of the finite bounded components.
6. The union A_(I(H)) is exactly E intersect T_D. It is dense in E because the analytic nontrivial U_D has no open zero set.

Finding: no critical error or gap.

### §6: Relative regular-open reconstruction (6.3)-(6.4)

1. A relative boundary point q of E in G_D is in boundary(H) by the previous argument. Since G_D is open, a sufficiently small one-sided boundary chart for H lies within G_D.
2. Every neighborhood of q in G_D contains an open piece of H. An open set disjoint from E is disjoint from closure(E), because each of its points has a neighborhood avoiding E.
3. These H pieces show q is not in the relative interior of the relative closure of E. Points outside that closure are also not interior; E itself is open. Therefore E=int_(G_D) closure_(G_D)(E).
4. Density of A_(I(H)) in E equates their relative closures. Substitution yields the exact reconstruction (6.4), including possible zero points in E.
5. Different unbounded common exteriors must have different excluded-index subsets. There are at most 2^N<=2^J subsets, proving conclusion 2 for E(D,H).
6. Bounded pockets of G_D intersect G_H are never assigned equality of physical fields by continuation. Relative reconstruction uses only E, its boundary in G_D, and actual nonzero components of U_D.

Finding: no critical error or gap.

### §7: Finite-union boundary geometry and regular openness

1. C is a finite union of compact closed obstacles, hence closed and contained in B_R. R^3\C contains the connected outside region; all unbounded components meet it, so its unbounded component O is unique.
2. If q in boundary(O) were outside C, a connected ball in R^3\C meeting O would place q in O. Hence boundary(O) is contained in C.
3. No boundary point of O lies in any open A_j, because each A_j is open and disjoint from O. Membership in the finite union C therefore puts q in boundary(A_j) for at least one index j.
4. The open obstacle pieces arbitrarily near q are disjoint from closure(O), so q cannot lie in int(closure O). This proves O=int(closure O).
5. For K=R^3\closure O, closure K=R^3\int(closure O)=R^3\O, so R^3\closure K=O and int(closure K)=R^3\closure O=K. The common boundaries are closure O\O.
6. Since O contains the outside of B_R, K is bounded. Each A_j, being open and disjoint from O, lies in int(R^3\O)=R^3\closure O=K.

Finding: no critical error or gap.

### §7: Common field, entire boundary trace, and filled-union equivalence

1. O is connected, unbounded, and in each pairwise common exterior, so it lies in each pair's unbounded component. All physical fields agree on O by Section 1.
2. For each fixed q in boundary(O), choose a fixed j with q in boundary(A_j). Every sequence in O tending to q lies in G_Aj, and the common field equals U_Aj there, so smooth exterior continuity gives a zero limit.
3. Assigning zero to the entire boundary is continuous also along sequences mixing exterior and boundary points, since assigned boundary values are zero. Thus no uniform choice of j near q is required.
4. Outside B_R the field equals a physical field, retaining its coefficient-one incident plane wave, outgoing scattered part, and full far field.
5. No Dirichlet well-posedness, Lipschitz boundary, or admissibility theorem for rough K is invoked.
6. For a pair D,H the same argument makes E regular open globally and the exterior of its filled union. Complement/closure maps are therefore inverse on the attained sets, proving the equivalent count.

Finding: no critical error or gap.

### §8: Upper-cone count and inclusion chains

1. If D is contained in H, closure D is contained in closure H, so G_H is contained in G_D. Admissibility makes G_H connected and unbounded; hence E(D,H)=G_H.
2. The identity H=R^3\closure G_H makes H uniquely recoverable from this exterior. Thus the at-most-2^J E values give at most 2^J competitors containing fixed D.
3. In a finite strict chain referenced to H0, exterior inclusions reverse. Equality of two exteriors would force equality of the regular-open obstacles, so every exterior inclusion is strict.
4. Whole-component membership makes excluded-index sets monotone increasing. Formula (6.4) rules out equal index sets for two distinct exteriors, so each chain step adds an index.
5. There are at most N<=J indices, hence at most J strict steps and J+1 members. This covers the N=0 endpoint as well.
6. Any totally ordered subfamily with J+2 distinct members has a finite sortable strict subchain of that size, a contradiction. A least element of an infinite family is not required.

Finding: no critical error or gap.

### §9: Finite actual generators and coverage of the entire fiber

1. The family of attained E(D0,H) values is nonempty because H=D0 is allowed, and has q<=2^J elements. A finite choice selects an actual competitor for each attained value.
2. Selecting D0 for E(D0,D0)=G_D0 leaves exactly s=q-1<=2^J-1 additional representatives; the proof counts additional members correctly.
3. The finite-list common exterior has a unique connected unbounded component E* by Section 7. Its K has all the boundedness, regular-openness, exterior, boundary-trace, and normalization properties already proved.
4. For arbitrary H, choose j with E(D0,H)=E(D0,D_j). The connected unbounded E* is in G_D0 intersect G_Dj and therefore in that pair's unbounded component, including when j=0.
5. Thus E* is contained in G_H and disjoint from H. Every point of the open H has a neighborhood avoiding E*, so H is contained in int(R^3\E*)=R^3\closure E*=K.
6. No injectivity of H into the attained E list is claimed or used. Representatives suffice to cover every member through the filled finite union.

Finding: no critical error or gap.

### §10: Conditional singleton corollary and exact scope

1. M<=1 gives J=0 and only one common exterior relative to D0, namely G_D0.
2. Then H is open and disjoint from G_D0, so H is contained in R^3\closure G_D0=D0.
3. If H differed from D0, the two would form a strict two-member inclusion chain, contradicting the already proved J+1=1 chain bound.
4. No small-M hypothesis is imposed on the unrestricted theorem. No assertion that the envelope is admissible, no unrestricted finiteness or singleton conclusion, and no actual distinct equal-data physical pair is deduced.
5. All four target conclusions follow from the verified sections with the original obstacle class and quantifiers. The first unproved arrow outside the declared theorem remains: finite-envelope bounds imply unrestricted uniqueness.

Hypothesis audit: All substantive hypotheses have identified uses: boundedness/compactness in radial localization and finite covers; one-sided smooth boundary in regular openness and boundary regularity; individual exterior connectedness in analytic continuation and upper cones; full complex equality in matching; the fixed unit incident wave, k>0 and |d|=1 in nonvanishing and two real directions; outgoing condition in decay and modal selection. Whole common-exterior connectedness and connected obstacle/boundary are never imposed.

Finding: no critical error or gap.

## Reference checks

The submitted proof has no named external-paper citation. The standard physical background was nevertheless queried with the full statement through `search_arxiv_theorems` first. The five returned neighboring statements were compared and rejected as whole-statement matches; none was silently substituted. Built-in web search then supplied the primary-source checks below.

### §1 and §3: Smooth physical boundary regularity

Invoked statement: A Helmholtz solution with homogeneous smooth Dirichlet boundary data on a one-sided C-infinity boundary is smooth up to every exterior boundary chart; on a fixed compact region its exterior derivatives of each fixed order are bounded.

Source: [John K. Hunter, Notes on Partial Differential Equations, §4.12, Theorems 4.30-4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf); pages 115-116.

Exact context: For a bounded C^(m+2) domain and uniformly elliptic divergence operator with C^(m+1) coefficients, a zero-trace H1 weak solution with forcing in H^m is in H^(m+2). The proof explicitly localizes by boundary flattening and a partition of unity.

Specialization checked: Apply the local estimates to each real component, with principal coefficients a_ij=delta_ij and -Delta f=k^2 f. Starting with local H1, repeat the estimate on nested charts and use Sobolev embedding. Cutoff commutator terms have the required regularity at each bootstrap step. Zero trace and smooth boundary apply to the total field; the radiation condition applies only to the scattered field. Compactness then gives a finite cover. Boundary-component connectedness is unnecessary.

### §1: Physical normalization and uniform far-field expansion

Invoked statement: For a bounded open obstacle D in R^3 with compact one-sided C-infinity boundary and connected exterior G_D=R^3 minus closure D, k>0, and incident plane wave exp(ik d dot x) with d in S^2, the outgoing sound-soft exterior Dirichlet total field solving (Delta+k^2)U=0 in G_D and U=0 on the entire boundary is smooth up to every exterior boundary chart, and its scattered field has the uniform expansion u^s(r omega)=exp(ikr)F(omega)/r+O(r^-2) as r tends to infinity, uniformly in omega in S^2.

Source: [Jeffrey Galkowski and E. A. Spence, Does the Helmholtz boundary element method suffer from the pollution effect? Definition 1.1 and Theorem 1.3(i)](https://arxiv.org/pdf/2201.09721); §1.1; §1.5, equations (1.8) and (1.10).

Exact context: The scalar model uses a bounded open obstacle, connected open exterior, fixed k>0, unit incident direction, u^I=exp(ik x dot a), zero total Dirichlet trace, and Sommerfeld radiation for u-u^I. The single-layer kernel in dimension 3 is Phi_k(x,y)=exp(ik|x-y|)/(4*pi*|x-y|), and u=u^I-S_k(partial_nu u). The representation is stated for this general scattering problem; nontrapping belongs to the later numerical main theorem and is not imported.

Specialization checked: The submitted class has the required smooth boundary and connected exterior, without requiring a connected obstacle. Its smooth normal trace on compact boundary is integrable. Uniformly for omega in S^2 and y on this compact boundary, |r*omega-y|=r-omega dot y+O(1/r). Substitution in the kernel gives Phi_k(r*omega,y)=exp(ikr)/(4*pi*r) exp(-ik*omega dot y)+O(r^-2). Integration against the fixed trace yields the stated uniform expansion and bounded far field. This is the audit's explicit specialization of the source representation, not an assertion that a search result literally states the whole queried sentence.

### §1: Outgoing spherical Hankel normalization

Invoked statement: For integer l>=0 and positive real z tending to infinity, h_l^(1)(z) is asymptotic to (-i)^(l+1) exp(iz)/z; h_l^(2)(z) has the incoming exp(-iz)/z behavior.

Source: [NIST Digital Library of Mathematical Functions, equation 10.52.4](https://dlmf.nist.gov/10.52.E4).

Exact context: The source uses spherical Hankel functions, not cylindrical Hankel functions. It states i^(-l-1) z^(-1) exp(iz), with i^(-l-1)=(-i)^(l+1).

Specialization checked: Set z=kr with k>0. The coefficient of exp(ikr)/r is (-i)^(l+1)/k, exactly as in the submitted proof. Outgoing selection and angular completeness therefore give the claimed matching argument.

The supplemental Colton-Kress PDF had garbled text extraction and unsuccessful web screenshots. It was not used to justify a claim. The scattering asymptotic is corroborated by the explicitly checked scalar layer representation and its compact-boundary kernel expansion. This retrieval limitation is recorded separately from mathematical findings.

## Scope limitations and first open arrow

There is no first unsupported or false line within the submitted theorem and proof.

Exactly one open arrow outside this audit's declared target is retained:

> Finite-envelope bounds -> unrestricted uniqueness for the original admissible obstacle class.

The report does not establish that the whole fiber is finite for arbitrary M, that its envelope is smooth or admissible, or that a distinct physical equal-data pair exists. The singleton conclusion retains the explicit M<=1 hypothesis. No formal proof or computational certificate is claimed.

## Reproducibility and artifacts

1. Read the frozen [prompt.md](prompt.md), then follow the numbered checks above in the original Section 1-10 order.
2. Inspect the current-run structured records in `../../memory/20260908T170835Z_e1cc172d6f3e/`: `statement_checks.jsonl`, `reference_checks.jsonl`, `failed_checks.jsonl`, `verification_reports.jsonl`, and `events.jsonl`.
3. The final [verification.json](verification.json) was validated by `validate_verification_output` and written by `write_verification_output`.
4. [STATE_DELTA.json](STATE_DELTA.json) records only this isolated audit; it makes no canonical state or Goal changes. [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd) records the proof dependencies.
5. Run `powershell -NoProfile -ExecutionPolicy Bypass -File ./VERIFY_ARTIFACTS.ps1` from this result directory to check the final JSON invariants and SHA-256 manifest.
6. `CHECKSUMS.sha256` covers the frozen prompt, this audit's final artifacts, and current-run memory files. It excludes itself and the runtime-owned live `log.md`, which can continue growing after the native worker writes its result.

No numerical mathematical claims are made, so there is no mathematical computation source or numerical certificate to reproduce. The runtime-owned `log.md` is an operational record, not mathematical authority.

