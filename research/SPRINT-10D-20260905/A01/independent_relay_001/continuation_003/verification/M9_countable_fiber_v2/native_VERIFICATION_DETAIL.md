# Sequential verification detail

The original supplied text remains in prompt.md. These checks preserve its textual order.

## Statement: hypotheses and input scope

Status: checked. Critical errors: 0. Gaps: 0.

- Fixed real k>0 and fixed d in S^2; p(x)=exp(ik x dot d) has coefficient exactly one.
- Admissible D is bounded open with compact C-infinity embedded one-sided boundary; components allowed; G_D connected.
- Physical sound-soft U_D solves Helmholtz in entire G_D, is zero on every boundary component, and U_D-p is outgoing.
- Equal data mean full complex far fields in a common normalization.
- Normal graphs may have arbitrarily large derivatives but have uniformly small height.
- For part 3 all defining functions are globally smooth, equal -1 outside one B_m, and limit belongs to A_m (regular zero and admissibility).

The proof is usable mathematical markdown. v1 in its title is a labeling discrepancy, not a change to the v2 theorem; the substantive targets are explicit and match.

## Dependencies and source context

Status: checked. Critical errors: 0. Gaps: 0.

- The cited obstacle-local-uniqueness result is declared context, not a black-box dependency; M2 and the prior shell sequence are explicitly excluded.
- Needed analytic inputs are original-boundary Dirichlet regularity, interior analyticity/UCP, Rellich outside a ball, and O(1/r) of the scattered field.
- The harmonic lift e^(ks) U satisfies (Delta_x+partial_s^2)(e^(ks)U)=0 because Delta_x U=-k^2 U, so analyticity follows for real and imaginary parts. Connected-domain identity gives UCP.
- Regularity is needed only on fixed smooth original obstacles, not on the rough difference.

External-paper statements and attribution are pending the mandatory reference-check stage.

## 1. The thin collar and its Poincare constant

Status: checked. Critical errors: 0. Gaps: 0.

- Boundedness makes Gamma compact; smooth one-sided boundary gives a globally oriented embedded surface and a common positive tubular radius, also for disconnected Gamma.
- J(q,0)=1; compactness and smoothness give uniform convergence J_min/J_max ->1 as rho decreases. Thus (J_min/J_max) pi^2/(16 rho^2)>k^2 is attainable for the fixed k>0.
- For compactly supported smooth v the fiber restrictions vanish near the interval endpoints +/-2rho; the sharp interval constant is (4rho/pi)^2=16rho^2/pi^2.
- Fiber derivative equals grad(v) dot nu(q), so its modulus is at most the Euclidean gradient norm. Weight comparison gives exactly inequality (2), separately or jointly for complex components.
- Density extends the inequality to H1_0(C_rho). For any open subset Omega, zero extension of its Cc-infinity approximants extends isometrically in H1 to C_rho; no boundary regularity of Omega is required.
- The strict lower bound excludes a nonzero H1_0 function on any such Omega with Rayleigh quotient k^2.

## 2. Geometry of arbitrary-height-small smooth graphs

Status: checked. Critical errors: 0. Gaps: 0.

- A graph |h|<rho in the 3rho tubular chart is embedded and has a smooth one-sided subgraph boundary; outside the collar the unchanged pieces glue away from that boundary.
- For continuous a with |a|<rho, the fiber homeomorphism is t -> a+(a+2rho)t/(2rho) for t<=0 and t -> a+(2rho-a)t/(2rho) for t>=0. Both slopes are positive (between 1/2 and 3/2), endpoints fixed, and inverse varies continuously.
- At collar endpoints the fiber map is identity, so its extension is an ambient homeomorphism of R^3 sending closure(D_0) to the closed a-subgraph obstacle.
- This homeomorphism sends the connected reference exterior to the new exterior; hence every smooth D_h is admissible, regardless of derivative size.
- For h,g, closure(D_h) union closure(D_g) is exactly the closed max(h,g) subgraph plus unchanged region. Its exterior equals G_h intersection G_g and is connected by the same continuous-height homeomorphism.
- Because obstacles agree outside the small collar, the symmetric difference, and in particular G_h intersection D_g, lies in C_rho. No finite number of sign components is used.

## 3. Equal data imply uniqueness throughout this collar: field equality and discrepancy geometry

Status: checked. Critical errors: 0. Gaps: 0.

- The difference of scattered fields is outgoing with zero full far field, since the fixed coefficient-one incident wave is identical. Rellich gives zero outside a ball.
- Section 2 establishes that G_h intersection G_g is connected. UCP therefore propagates equality to that whole domain, without assuming arbitrary obstacle pairs have connected intersection exteriors.
- If h differs from g, continuity gives a strict inequality on a nonempty open patch after possibly swapping the labels. O=G_h intersection D_g consists exactly of fibers h(q)<t<g(q).
- A component Omega of O is nonempty, open, bounded and in C_rho; openness follows from local connected balls in an open Euclidean set.
- Its closure lies in the closed original exterior of D_h. Original smooth-boundary regularity bounds U_h and its first derivatives on that compact set; no uniform bound over h,g is required.
- A component boundary cannot meet O: any ball in O meeting the component is in that component. Thus each boundary point is on an original boundary.
- On boundary(D_h), U_h is zero. On boundary(D_g) within G_h, a small ball is in G_h and exterior points for D_g give U_h=U_g; continuity then gives U_h=0. Common boundary points are covered by the first case.
- If U_h vanished on Omega, UCP on the connected G_h would force it to vanish throughout G_h. This contradicts |p|=1 and u_h^s=O(1/r). Thus its restriction U is nonzero.

## 3. Equal data imply uniqueness throughout this collar: cutoff, zero set and energy identity

Status: checked. Critical errors: 0. Gaps: 0.

- Omega has finite volume, and U and grad U are bounded on its closure from the original exterior; consequently U is in H1(Omega).
- For fixed epsilon, chi(|U|/epsilon)U is smooth where U is nonzero; where U is zero it vanishes on an open neighborhood. It is therefore smooth on Omega, also for complex U.
- The closure of its support is contained in {|U|>=epsilon} in the compact closure of Omega, disjoint from every boundary point. Hence it is compactly supported in Omega.
- L2 convergence follows from boundedness and pointwise convergence. At nonzero U, |grad |U||<=|grad U| and the cutoff derivative term has factor |U|/epsilon<=2 on its support. The gradient difference is bounded by a fixed multiple of |grad U| in the shrinking sublevel region.
- Choose a real or imaginary analytic component f that is not identically zero on connected Omega. At any zero of f a first nonzero derivative has finite order; otherwise its Taylor series and the analytic identity theorem force f identically zero.
- For a minimal nonzero multiindex alpha of order r and alpha_i>0, D^(alpha-e_i) f vanishes at that point and has a nonzero i-th derivative. Thus the zero set lies in the union, over countably many derivatives, of their regular zero-level hypersurfaces; each is locally a graph and has 3D measure zero.
- The complex zero set is a subset of that scalar zero set. Gradient estimates and dominated convergence, disregarding this null set, yield H1 convergence of the compactly supported smooth cutoffs to U.
- Testing the weak Helmholtz equation with these cutoffs (complex conjugated in the weak pairing) and passing to the H1 limit gives integral |grad U|^2=k^2 integral |U|^2.
- Zero extension puts nonzero U in H1_0(C_rho); the strict collar inequality contradicts this identity. Therefore h=g and part 2 follows.

## 4. Defining-function neighborhoods: second countability and representation

Status: checked. Critical errors: 0. Gaps: 0.

- The C1 topology on X_m is the subspace topology of f -> (f,partial_1 f,partial_2 f,partial_3 f) in C(closed B_m)^4; equality outside B_m makes this embedding injective.
- Rational-coefficient polynomials form a countable uniformly dense family on the compact ball by real Stone-Weierstrass and coefficient approximation. The uniform function space is separable metric and hence second countable.
- Finite products and arbitrary subspaces of second-countable spaces are second countable. Thus X_m, A_m and later Y_m are second countable; no completeness or Baire claim is made.
- For any nonempty admissible D choose an integer m with closure(D) strictly inside B_m and a sufficiently small normal tube also inside B_m. A smooth scalar profile of signed distance equal -t near zero and constant positive/negative on the two far sides glues to constants away from the tube.
- The resulting global f has exactly the original D as {f>0}, nonzero derivative at every zero, and is -1 outside B_m. This works for disconnected boundaries and arbitrary permitted topology.
- The constant f=-1 represents the empty obstacle and has zero as a vacuous regular value.

## 4. Defining-function neighborhoods: C1 stability and graph reduction

Status: checked. Critical errors: 0. Gaps: 0.

- For f in A_m, any zero is a boundary point of {f>0}, since a regular zero changes sign locally; continuity gives the reverse inclusion. Therefore f^{-1}(0)=Gamma.
- The outward normal is -grad f/|grad f| on Gamma because f>0 on the interior, so partial_t(f composed with Phi)=-|grad f|<0 there.
- Compactness gives a uniform negative derivative bound on a sufficiently small closed tube. The thin-collar estimate persists after shrinking rho.
- On the compact part of closed B_m outside a still smaller open collar, f has no zero and hence a positive minimum of |f|; outside B_m all X_m functions equal -1.
- Choose the C1 distance small enough to preserve that sign and the negative normal derivative. Endpoint signs and strict fiber monotonicity give exactly one root per fiber, in |t|<rho.
- The parameter-dependent implicit function theorem gives a smooth global h_g: local smooth roots agree on overlaps by uniqueness. There are no other zeros, so g^{-1}(0) is regular and D_g is exactly this normal graph.
- Section 2 supplies admissibility of D_g; hence the constructed neighborhood V_f is open in X_m and contained in A_m. Section 3 gives equality of obstacles for any two members with identical data.
- For empty D_f, regularity excludes zeros (each would create a positive side); therefore f<0. Its maximum on closed B_m is strictly negative, so a small uniform neighborhood contains only empty D_g.

## 5. The entire original fiber is at most countable

Status: checked. Critical errors: 0. Gaps: 0.

- For fixed F, Y_m is a subspace of the second-countable A_m; no continuity of the far-field map is required.
- For each represented obstacle D, E_D is nonempty by its indexing and the E_D are disjoint and partition Y_m.
- At f in E_D, V_f intersection Y_m contains only defining functions for D, since all data equal F and Section 4 gives actual pairwise local uniqueness. Thus every E_D is relatively open.
- Each nonempty open E_D contains a nonempty element of a fixed countable base. Assigning the least possible base index is injective across disjoint E_D, proving countability.
- Each admissible D, including the permitted empty obstacle, is represented for some positive integer m by Section 4. A countable union over m proves part 1 for the complete original class.

## 6. Compact-family finiteness and the precise degeneration consequence

Status: checked. Critical errors: 0. Gaps: 0.

- The V_f for f in K form an open cover of K in the specified C1 topology. Compactness yields a finite subcover.
- Every fixed-data obstacle represented by K occurs in at least one of these finitely many neighborhoods, each of which permits at most one such obstacle. Thus at most N distinct obstacles occur, proving compact-family finiteness without closedness of the fiber.
- For a sequence of elements of A_m converging to f in A_m, {f,f_1,f_2,...} is compact: the cover element containing f contains the tail, and only finitely many terms remain. Compact-family finiteness rules out infinitely many distinct equal-data obstacles.
- If 'defining functions f_j in X_m' in the statement is read without requiring regularity of every initial f_j, Section 4 already gives a stronger direct argument: eventually f_j lies in V_f subset A_m and all tail members with data F represent the same obstacle. One may discard a finite prefix before forming K. This routine tail qualification does not add a hypothesis to the statement.
- The compactness conclusion is only for compact subsets of A_m in the specified defining-function topology; no implication from bounded geometric extent or weak set convergence is asserted.

The sentence asserting K is contained in A_m is understood for sequences in A_m; the already-proved open-neighborhood property supplies the finite-tail argument for the statement's broader literal wording.

## 7. Hostile checks, scope and the still open original arrow

Status: checked. Critical errors: 0. Gaps: 0.

- The geometric proof uses max(h,g) and does not assume finitely many difference components.
- The global countability argument covers all defining functions and therefore all permitted topologies; local graph charts do not impose a global topological restriction.
- Nonlinear uniqueness, rather than injectivity of a derivative, is the input to the topological argument.
- The diagnostic S={1/n:n>=1} is infinite and discrete but not compact; its closure in [0,1] adds the non-isolated point 0 and is not discrete. This is correctly identified as a purely topological example.
- Prior relay claims are not used as evidence and no physical nonunique pair is asserted.
- Countability and compact-family finite fibers do not establish global injectivity; the stated first open arrow for the original full uniqueness route is correctly left unresolved.
- Reproduction is an analytic proof audit, not a floating-point experiment or formal proof.

## Source checks

Exact expanded statements and raw retrieval results are preserved in logs/reference_checks.jsonl and logs/events.jsonl. The primary source PDF and page renders are in references/.

### Dependencies and source context: Stefanov-Uhlmann Theorem 1

Source obstacles are compact sets O with C2 boundary and connected complement in R^n, n>=2; the candidate uses O=closure(D), n=3 and C-infinity one-sided boundaries. Source k_0=k and theta_0=d; its complex amplitude equality for all observation directions is exactly the relevant equal-data condition, up to the harmless common fixed normalization. omega_n denotes unit-ball volume.

The source attribution is correct. The candidate does not import this theorem, so its small-volume containment hypotheses are not silently assumed for the global countability claim. Local uniqueness is separately proved in Sections 1-3.

Source: [author manuscript](https://www.math.purdue.edu/~stefanov/publications/obst.pdf). Author manuscript page 1 definitions; page 2 Theorem 1 and normal-coordinate consequence; page 3 proof.

### Dependencies and source context: Stefanov-Uhlmann Proposition 1

The rendered source defines Omega_int=R^n minus closure(Omega_ext), not R^n minus Omega_ext. The overbar disappears in extracted web text. This open filled region includes interior obstacle union and bounded components cut off from infinity. The two volume conditions concern Omega_int minus O_i, not merely the raw symmetric difference.

The proof correctly identifies filled differences and does not replace them by small Hausdorff distance, raw symmetric difference or ball containment. Its own graph topology eliminates trapped common-exterior components locally. No use of the source proposition as a global black box occurs.

Source: [author manuscript](https://www.math.purdue.edu/~stefanov/publications/obst.pdf). Author manuscript page 2 definition and Proposition 1; rendered source_page-2.png confirms the closure overbar.

### Dependencies and source context / Section 3: Rellich and discrepancy argument

The manuscript's Proposition 1 proof on page 3 explicitly uses Rellich, continuation, a component G of the filled difference, and the need to approximate by compactly supported smooth functions. It refers that approximation to Colton-Kress. The candidate supplies its own cutoff proof instead of importing that secondary reference.

The candidate strengthens the needed equality region locally by separately proving the entire graph-pair common exterior connected. It verifies all boundary cases and H1_0 directly. The standard outgoing Helmholtz uniqueness and regularity assumptions hold for its original smooth exterior problems.

Source: [author manuscript](https://www.math.purdue.edu/~stefanov/publications/obst.pdf). Author manuscript page 3, proof of Proposition 1; source_page-3.png visually checked.
