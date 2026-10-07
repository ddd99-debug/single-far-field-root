# Independent verification result

Terminal verdict: PROVED

Run: 20260909T000634Z_4972252e1132
RH_MODE: AUDIT_RH
Model policy: gpt-6-astra / ultra for root and both mathematical helpers.
Allowed history: the user-supplied statement and complete proof with appendices, verification instructions, and primary mathematical sources. No previous verdict was a premise.

## Theorem and hypotheses

This result concerns exactly the supplied scoped statements A-C: strict spectral and nodal-volume necessities for physical zero-boundary regions; actual discrepancy regions for equal-far-field obstacles; the three-dimensional complex-component count; and all stated common-exterior, upper-cone, chain and finite-envelope bounds.

The fixed incident field is the coefficient-one plane wave with k>0 and d in S². Obstacles are bounded open sets with compact one-sided smooth boundary and connected exterior. Neither obstacles nor their boundaries are assumed connected. Every rough-region Sobolev space is the H1 closure of compactly supported smooth functions.

## Decision and dependency boundary

The complete new proof and all ten sections of the retained proof pass the sequential check. Twenty structured statement-check records and four reference-check records are preserved in the run memory and the bundled evidence. There are zero critical errors and zero gaps. The earlier factor-two argument remains valid; the new positive first-eigenfunction direction proves the stronger factor-three count.

The imported Faber--Krahn theorem is verified in [Brasco and Franzina, printed p.7, (2.6)](https://cvgmt.sns.it/media/doc/paper/520/HKSp_final_rev.pdf). Its closure definition is on p.4. The exact p=2, N=3 specialization matches the variational problem. Equality is used only modulo null sets. The source's p.9 asymmetry discussion and [Brasco, De Philippis and Velichkov, pp.1-3](https://arxiv.org/pdf/1306.0392) corroborate this necessary equality conclusion. Quantitative stability is not added as a premise of the candidate.

The required arXiv searches preceded the formal reference checks and returned no exact matches. Direct primary-source web fallback discharged the references. Search misses were not classified as false mathematical claims. The optional web screenshot cache miss did not obstruct inspection of the downloaded PDF and local text extraction.

## First unsupported or false line

None was found within the supplied scoped theorem and proof. The unproved implication from a finite set of exposed common exteriors to an injective encoding of all arbitrary smaller fillings lies outside the asserted conclusions and is not used.

## Sequential proof checks

### 1. Main §1: physical and variational foundations

1. Smooth one-sided compact original boundary yields bounded U and first derivatives on each fixed compact portion of the closed exterior; a finite boundary cover suffices and requires no uniformity over obstacles.
2. Multiplication by exp(kt) makes a real Helmholtz solution harmonic in four dimensions, giving interior analyticity; continuation is used only in a connected physical exterior or the unbounded common component.
3. Outgoing O(1/r) decay and the retained spherical-mode Rellich argument match the prescribed same coefficient-one incident wave.
4. One-sided smoothness implies regular openness of each obstacle; intersections of exteriors are not assumed connected.
5. Zero extensions of C_c^infinity approximants embed H10 of every bounded open set in H10 of a containing cube. Poincare, Rellich compactness and the real variational spectrum therefore apply without nodal-boundary regularity.
6. Sobolev truncation chain rule and gradient zero a.e. on a level set justify later limiting operations.

Critical errors: none. Gaps: none.

### 2. Main §2: compact truncations and rough H10 restrictions

1. For f continuous on the compact closure of bounded A and zero on its boundary, {|f|>=epsilon} is compactly contained in A.
2. T_epsilon(f) is an H1 function with compact support inside A; zero extension and local mollification give H10 membership.
3. The function difference is L2-small by the uniform epsilon bound and finite volume; the gradient difference converges to zero a.e. using grad f=0 on {f=0}, with an L2 dominating function.
4. Closedness gives f in H10(A). Applied separately to U's real parts, physical bounds give all hypotheses on Omega, including possible original-boundary contact.
5. The interior weak Helmholtz identity extends by H10 density to every H10 test, yielding both eigenfunction equations and their mixed energy identities.

Critical errors: none. Gaps: none.

### 3. Main §3: independence, simplicity and three eigenvalue directions

1. Any real dependence on a nonempty exterior open set analytically continues throughout connected G_D.
2. On rd the physical projection is A cos(kr)+B sin(kr)+O(1/r). A phase-maximizing sequence r_n→infinity contradicts global vanishing unless A=B=0.
3. Compactness attains the first Rayleigh quotient. The absolute value minimizer solves the weak equation; interior regularity and the strong minimum principle make it strictly positive.
4. Every nonzero first eigenfunction is a minimizer; its absolute value is everywhere positive. Two independent first eigenfunctions would have a nonzero combination vanishing at an interior point, contradicting this. Thus lambda_1 is simple on connected rough Omega.
5. Two independent eigenfunctions at k² imply lambda_1<k². Testing their equations with the first eigenfunction gives L2 orthogonality; the equations also give gradient orthogonality.
6. The span of phi_1,v,w has real dimension three and all Rayleigh quotients at most k²; min-max gives lambda_3<=k².
7. Every nonzero projection is continuous and orthogonal to strictly positive phi_1, so it must take both positive and negative values.

Critical errors: none. Gaps: none.

### 4. Main §4: strict real nodal-domain volumes

1. A nodal component is open. At an interior boundary point a nonzero sign value would create a connected sign ball joining the component, a contradiction; at the boundary of Omega the inherited physical trace is zero.
2. Bounded physical gradients give H1 on each bounded N, and the truncation lemma gives H10 without regularity assumptions.
3. Testing the inherited Helmholtz equation by its nonzero nodal restriction gives quotient k². Faber--Krahn algebra gives |N|>=4pi^4/(3k³), conditional here only on the separately checked exact dependency.
4. At equality the FK equality implication supplies a ball B of radius pi/k agreeing a.e. with N. H10 zero extension F is H1(R3) with weak gradient 1_N grad f; continuous zero trace makes F continuous globally.
5. F vanishes a.e. outside B. Continuity makes it vanish everywhere on the open exterior and on the sphere. It therefore belongs to H10(B) by the same truncation argument.
6. Null-set equality transfers both integrals and nonzero mass to B. The ball radial eigenfunction sin(kr)/r is positive inside radius pi/k, has H10 zero trace and eigenvalue k²; orthogonality to a positive first eigenfunction identifies k² as lambda_1(B).
7. The first Rayleigh quotient and simplicity identify F on B with a nonzero scalar multiple g of that radial function.
8. The power series of sin(kr)/r in r² makes g an entire Helmholtz field. N intersect B is nonempty open, and f=g there pointwise by continuity.
9. Unique continuation compares f and this independently entire g on connected G_D only; it does not continue the physical field across the obstacle.
10. The estimate g(rd)=O(1/r) contradicts the nondecaying physical projection sequence. Thus equality is impossible.
11. At least one positive and one negative domain exist. Arbitrarily many disjoint domains of volume >c_k would contradict finite |Omega|, so q is finite; summing gives |Omega|>q c_k and >2c_k without assuming a zero set of measure zero.

Critical errors: none. Gaps: none.

### 5. Main §5: actual discrepancy regions

1. Equal far fields give matching only outside a common ball and then in E, the unbounded common exterior.
2. H_j=G_j minus closure E is bounded open. Distinct regular-open obstacles imply D_2 minus closure D_1 or the reverse is nonempty; such an open-interior point lies in the corresponding H_j.
3. A component Omega of H_j is bounded connected open; a boundary point cannot lie inside H_j because a connected ball there would join the component.
4. Consequently its boundary lies in partial G_j union partial E. A boundary point of E is on at least one original boundary; an interior common-exterior ball would otherwise join E.
5. Original boundary portions carry U_j=0. At partial E intersect G_j the other original boundary trace and equality along E give U_j=0. These cases cover the whole boundary continuously.
6. Every such component satisfies the preceding analytic and Sobolev hypotheses. No equality in a bounded common-exterior component is needed.

Critical errors: none. Gaps: none.

### 6. Main §6: localization and 3N<=M

1. A common reference field is nonzero beyond A. A farthest point q of a competitor with radius at least A lies on its boundary, outside the reference obstacle.
2. The radial ray tq for t>1 lies outside both closures and joins infinity. Equality there and continuous boundary values contradict the reference field's nonzero value at q.
3. Thus a single larger R contains all competitor closures, and all fields equal the reference beyond R. Choosing L>R gives a common cube.
4. The connected outside region belongs to a single unbounded complex nonzero component; every unbounded component intersects it and every bounded component lies inside B_R.
5. Every bounded complex component has whole continuous zero boundary values, so the preceding H10, independence, first-eigenfunction and strict first-eigenvalue results apply.
6. Each of its v,w,phi extends by zero into H10(Q). Weak gradients vanish outside that component. Disjoint supports give L2 and gradient orthogonality between components.
7. Within a component phi is orthogonal to v,w in both products, while the v,w mixed identity holds. This yields a 3m-dimensional direct sum with Rayleigh quotients <=k².
8. The cube normalization L^(-3/2), eigenvalues pi²|n|²/(4L²), and Parseval identities are correct with real multiplicities.
9. If 3m>M, the projection to the M low modes has a nonzero kernel; its spectral quotient is >k², contradicting the subspace bound. Finite-subcollection reasoning excludes infinitely many components.
10. This count uses neither Faber--Krahn nor its equality case.

Critical errors: none. Gaps: none.

### 7. Main §7: reconstruction, finite filled unions and full encoding conclusions

1. A relative boundary point of E(D,H) inside G_D lies on partial H. Matching from E therefore forces U_D=0 there.
2. Path connectedness of open nonzero components prevents crossing that boundary. The unbounded component is included and only the bounded components can be excluded.
3. The remaining-component union A_I equals E intersect {U_D!=0}, dense in E because an analytic physical field has no open zero set.
4. At every relative boundary point of E, one-sided smoothness of H supplies open H points disjoint from closure E in every relative neighborhood. Thus E is regular open relative to G_D and is recovered as int_G_D(cl_G_D A_I).
5. This makes excluded index sets injectively encode E, not arbitrary H. There are at most 2^N such exteriors.
6. For a finite list, every boundary point of its unbounded common exterior O lies on at least one original obstacle boundary. Its one-sided interior similarly proves O=int cl O.
7. With K=R3 minus closure O, complement identities give K regular open, G_K=O, partial K=partial O; K is bounded and contains all listed obstacles.
8. All listed fields coincide on O. For any fixed boundary point a selected original zero-trace field establishes the common field's continuous zero limit there, including junctions.
9. If D subset H, connected G_H gives E(D,H)=G_H; regular openness recovers H. Hence the upper cone contains at most 2^J_3 members.
10. A finite strict chain relative to its smallest member has nested, strictly increasing excluded-index sets, so at most N+1 members. Any larger total order would contain a forbidden finite chain.
11. Choose one actual representative for each attained E(D_0,H), with D_0 representing its own value. Their unbounded common exterior E_* lies in every matched E(D_0,H).
12. Every H is open and disjoint from E_*, hence H subset int(R3 minus E_*)=R3 minus closure E_*=K. The finite-union topology and trace conclusions apply.
13. No smoothness of K, equality in hidden common pockets, or injectivity of smaller fillings is inferred.

Critical errors: none. Gaps: none.

### 8. Main §8: dependencies, duplication and scope

1. The old factor-two appendix is retained as a weaker result; new Sections 3 and 6 establish factor three independently and Section 7 substitutes it into all encoding bounds.
2. Strict-volume and component-count arguments have distinct quantitative dependencies. Phase winding is neither used nor claimed as a new theorem.
3. The first squared lattice norms are 3 and 6, with multiplicities 1 and 3, giving low cube counts 0,1,4; M<=2 thus adds no cube-size interval over M<=1.
4. Neither unrestricted family finiteness nor original uniqueness/counterexample follows from a finite list of common exteriors or a possibly nonsmooth envelope; the statement explicitly respects these limitations.

Critical errors: none. Gaps: none.

### 9. Companion PRIMARY_DEPENDENCY.md: stated dependency and specialization

1. The declared import is the variational first-eigenvalue Faber--Krahn inequality on arbitrary finite-volume open sets, with only the necessary equality conclusion of agreement modulo null sets with a ball.
2. The physical application uses bounded nodal regions, so Poincare makes gradient-norm closure and the specified H1-norm closure equivalent.
3. For p=2 and N=3, lambda_1(B_1)=pi² and omega_3=4pi/3 produce |A|^(2/3)lambda_1(A)>=(4pi/3)^(2/3)pi².
4. No nonlinear spectral claim, literal geometric equality of rough domains, or obstacle uniqueness is used. The source locator and exact contextual match remain for external reference verification.

Critical errors: none. Gaps: none.

### 10. Retained appendix §1: physical background and uniform containing ball

1. The harmonic lifting argument gives interior analyticity without analytic obstacle boundary.
2. Outside a ball the spherical harmonic coefficient solves the stated radial ODE. Outgoing behavior selects h_l^(1); its leading coefficient c(-i)^(l+1)/k forces c=0 when the far field vanishes. Completeness then gives equality outside the ball and continuation only through E(D,H).
3. The farthest-point ray argument is valid for every nonempty competitor and gives a common strict containing ball. Empty competitors cause no exception.
4. Regular openness gives D=R3 minus closure G_D. The reference field's outgoing decay makes all fields nonzero beyond the same R after matching.

Critical errors: none. Gaps: none.

### 11. Retained appendix §2: two real field directions

1. Real dependence continues analytically on connected G_D.
2. The two explicitly chosen phase sequences on rd give the two coefficients separately zero.
3. Thus the complex zero set has no open subset, and both directions are independent on every nonempty exterior open set without a global phase lift.

Critical errors: none. Gaps: none.

### 12. Retained appendix §3: amplitude cutoffs on bounded components

1. Nonvanishing on the connected outside region gives exactly one unbounded nonzero component and confines every bounded one to B_R.
2. The full component boundary has continuous zero field value, by a nonzero-ball argument internally and the original zero trace externally.
3. On a fixed original exterior, compact smooth-boundary and interior regularity bound U and its first derivatives near closure B_R.
4. rho=|U| is smooth and positive on the component, with the stated gradient formula and Cauchy--Schwarz bound.
5. The cutoffs chi(rho/epsilon)v and chi(rho/epsilon)w are genuinely smooth compactly supported functions inside the component because rho vanishes on its boundary.
6. The derivative term is supported where epsilon<rho<2epsilon, so |f|/epsilon<=2 and the displayed uniform gradient bound holds.
7. Pointwise convergence and the bounded-domain dominating gradient give H1 convergence of zero extensions. The limits lie in H10(Q) and H10(Omega), with gradients equal to the zero-extended interior gradients.

Critical errors: none. Gaps: none.

### 13. Retained appendix §4: mixed identity and 2m-dimensional span

1. Testing by the compactly supported cutoffs and passing by H1 convergence yields all four mixed energy equalities.
2. L2 linear dependence of zero extensions implies pointwise dependence on the open component by continuity, contradicted by the physical independence proof.
3. Different components are orthogonal in L2 and gradient inner products by their zero-extension gradient formulas.
4. The 2m-dimensional direct sum has exact quotient k², without topological assumptions about a phase lift or an intersection of exteriors.

Critical errors: none. Gaps: none.

### 14. Retained appendix §5: cube spectrum and retained factor-two count

1. The cube sine normalization, eigenvalues, real multiplicities and H10 Parseval formulas agree with those used in the new proof.
2. M includes full eigenspaces at the threshold. Any nonzero function perpendicular to all low modes has strictly greater quotient.
3. Projection dimension gives 2m<=M, and the finite-subcollection argument proves N<=floor(M/2). This retained weaker assertion is consistent with the strengthened 3N<=M.

Critical errors: none. Gaps: none.

### 15. Retained appendix §6: encoding entire common exteriors

1. Boundary points relative to G_D belong to partial H and are U_D zeros.
2. Paths in nonzero components cannot cross that relative boundary. The unbounded component is included, giving the exact remaining-component identity.
3. Analytic nontriviality makes that union dense in E.
4. One-sided H charts give open points outside closure E in every relative boundary neighborhood. This proves relative regular openness and the exact reconstruction formula.
5. Only E is encoded by excluded indices; no equality is inferred in hidden common-exterior components.

Critical errors: none. Gaps: none.

### 16. Retained appendix §7: finite unions and continuous boundary values

1. The complement of a finite union of closed bounded obstacles has a unique unbounded component because it contains a connected outside region.
2. Every boundary point of that component lies on at least one individual boundary; finite union membership and exclusion of obstacle interiors justify this.
3. One-sided interiors at such a boundary point prove the exterior is regular open. Complement identities give the stated regular-open K, its connected exterior and equal boundary.
4. Open obstacles disjoint from the exterior lie in K. Boundedness follows from the common outside region.
5. At each boundary point one chosen original field, equal to the common field on O, supplies a continuous zero limit. This establishes the trace without requiring regularity or well-posedness of a new rough-obstacle problem.

Critical errors: none. Gaps: none.

### 17. Retained appendix §8: upper cones and inclusion chains

1. When D subset H, connectedness of G_H identifies E(D,H)=G_H, and regular openness recovers H.
2. Strictly nested obstacles have strictly nested exteriors and strictly increasing excluded sets by reconstruction, giving at most J+1 chain members.
3. An arbitrary larger totally ordered family would have a forbidden finite subchain, so no minimum of an infinite order is assumed.

Critical errors: none. Gaps: none.

### 18. Retained appendix §9: finite actual representatives

1. Choose an actual obstacle for each attained common exterior, choosing D_0 for its own value. The number of choices is bounded by 2^J.
2. The unbounded common exterior of the finite chosen family lies in the matched common exterior for every competitor.
3. Every competitor is open and disjoint from that exterior, so belongs to its filled union. The earlier finite-envelope conclusions apply.
4. The argument does not encode arbitrary hidden fillings injectively or assert that the finite envelope is admissible.

Critical errors: none. Gaps: none.

### 19. Retained appendix §10 and final verification boundary: scoped consequences

1. Under M<=1 the retained J vanishes, so there is only E(D_0,D_0)=G_D0. Each H is then contained in D_0 by openness and regular openness.
2. A distinct such H would make a two-member inclusion chain, contradicting the bound. The stated restrictive singleton corollary is valid.
3. For general M the proof makes no unrestricted uniqueness, all-family finiteness or counterexample claim.
4. The complete supplied new argument and all ten retained sections have been checked; no historical verification verdict was used.

Critical errors: none. Gaps: none.

### 20. Final hypothesis and dependency audit

1. k>0, d in S² and the coefficient-one incident wave are essential in the phase subsequence and radial comparison.
2. Connectedness is used for the original exterior continuation, positive first eigenfunction/simplicity on Omega, E matching and containing-competitor exteriors; disconnected obstacles/boundaries are fully allowed.
3. Boundedness provides compact closures and finite-volume estimates; original compact one-sided smooth boundary provides exterior regularity and regular openness, not rough-region boundary regularity.
4. H10 is always the closure-defined space; zero-extension gradients and all mixed terms are justified.
5. Common normalization and full complex far-field equality are used for Rellich matching. No bounded-pocket matching occurs.
6. The common R and cube are fixed for the entire family by the farthest-point localization, discharging the spectral helper's explicit condition.
7. All pending external dependency checks are discharged. No earlier verdict, author history, nonlinear spectral theorem, hidden formal axiom or numerical evidence is a premise.
8. No first unsupported implication was found within scoped A-C. An injective encoding of arbitrary smaller fillings is not proved or claimed; it remains outside the scope.

Critical errors: none. Gaps: none.

## Independent review and root reconciliation

One helper independently stressed rough H10 membership, positivity and simplicity, null-set equality handling, strictness and the three-dimensional spectral construction. A second helper stressed discrepancy geometry, localization, relative regular openness, chains and finite generators. Both used the specified model pair. Their feedback was conditional on dependencies outside their bounded tasks; the root independently discharged those conditions.

In particular, the cube is common to the entire family because of the farthest-point localization, not merely chosen after a finite component list. The zero-boundary implication is restricted to partial E intersect G_D; no assertion that all of partial H is a zero set of U_D is adopted. Root acceptance rests on the reconstructed arguments and verified dependencies.

## Scope limitations

This audit does not promote a canonical project claim or resolve the original unrestricted obstacle problem. It does not prove unrestricted finiteness of the full family, singleton uniqueness, or existence of a physical counterexample. It does not assume equality of fields on bounded common-exterior pockets, smoothness or admissibility of the envelope, or injectivity of its hidden fillings. The proof provides no uniform positive volume margin. No Lean proof, numerical certificate or executable mathematical computation was produced.

## Reproducibility

1. Use INPUT_PACKET.md, a snapshot of this run's native prompt, for the exact supplied statement and full markdown proof, including PRIMARY_DEPENDENCY.md and the complete retained appendix.
2. Read the twenty statement-check records in textual order in logs/statement_checks.jsonl; audit_evidence.json contains the aggregation used for synthesis.
3. Inspect sources/HKSp_final_rev.pdf at printed pp.4, 7 and 9, and sources/1306.0392.pdf at pp.1-3. Corresponding full text extractions are included. SOURCE_MANIFEST.json records URLs, hashes, byte counts and the roles of the files.
4. The extractions use the existing command: pdftotext -layout INPUT.pdf OUTPUT.txt. No installation or replacement interpreter was used.
5. Check logs/reference_checks.jsonl for raw theorem-search outputs, exact context comparisons and the web-fallback results. Check logs/failed_checks.jsonl for the distinction between retrieval limitations and mathematical findings.
6. Read verification.json, which was validated and written by the native verification MCP tools. Both finding arrays must remain empty for verdict correct; repair_hints is then empty.
7. Validate the artifact bytes against CHECKSUMS.sha256. The checksum manifest covers the named immutable audit artifacts and memory snapshots; it excludes itself and the runtime-managed live log.md and original prompt.md. INPUT_PACKET.md preserves the input bytes. The supporting files record an isolated audit only; no Git, B-side, frozen-source, canonical-control or Goal action was performed.
