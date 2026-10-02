# R2 independent nonauthor review — C101 / c018_topology/T006 / submission01

This is R2's first report on the exact frozen object. It is to remain unchanged; any subsequent assessment belongs in a separately bound addendum. The assessment is an independent mathematical reconstruction, not an adoption of the author's conclusion or of another review.

## Assessment and role boundary

I find the complete statement supported by the frozen proof in its stated local scope. I found no unsupported implication requiring carrying mathematics, and supplied no carrying repair. In particular, the proof goes beyond an obstruction to an initially differentiable branch: the finite-dimensional analytic zero-set argument excludes arbitrary accumulating exact states, after an exact elimination of the unrestricted outer wall.

This assessment concerns a fixed finite inner degree bound N, arbitrary smooth nearby outer graphs, the specified mixed-source family, and sufficiently small positive t. It does not establish the general CB/SC target, unrestricted inner geometry, the original pure-plane case t=1, or any full post-chart forcing-cost/range estimate. It is not a verifier-service result, a formal proof, or a root acceptance/archive decision.

Assignment: independent NONAUTHOR R2; RH_MODE=RETHLAS_ONLY; requested model/effort gpt-6-astra / ultra; fork_context=false; backend UNKNOWN. The session does not expose an independently inspectable exact model identifier or effort setting to this reviewer. The requested pair is therefore recorded as the assignment, not falsely reported as separately attested runtime metadata. No other model was selected or invoked, and no descendant, author, or reviewer context was created.

## Exact object and read scope

All paths here are relative to the supplied generation workspace unless otherwise stated. I read the entire standalone statement and the entire 407-line proof. The first combined read was output-truncated, so I subsequently read every proof line in two untruncated, numbered ranges, 1–195 and 196–407. Conclusions are based on those complete reads.

| Frozen file | Bytes | SHA-256 observed |
| --- | ---: | --- |
| results/c018_topology/T006/submission01/STATEMENT.md | 3651 | a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518 |
| results/c018_topology/T006/submission01/PROOF.md | 34497 | 3cb5e977e341f56b6f0f4065f07dfd2ffc75738646d34520a35c2e4054d98c23 |
| results/c018_topology/T006/submission01/DEPENDENCIES.json | 1447 | 0458330cae1b2ee50378cc1d082a1de2de0b69a9f92ae74f37a057e1ed38d137 |
| results/c018_topology/T006/submission01/FREEZE_BINDING.json | recorded in evidence | f857e9b89a59bd59f0bf219a1d18aacf79666f614c66cfd8f1df30bed24b9d40 |

The first two hashes agree with the assignment. A direct string comparison also confirmed that the body of the standalone statement, after removing its title and trimming surrounding whitespace, equals the final theorem's statement in the proof. This comparison does not replace the byte bindings above.

The sole research-paper dependency inspected was the allowed LOCAL_ONLY primary source:

* `results/c018_topology/T006/authors/C/downloads/Bierstone_Milman_1988.txt`, 103111 bytes, SHA-256 `740a6252efb6c14752ac8920dba19ed6d8cd11832f01bd083c77eacf863faead`.
* The corresponding `.pdf` was hashed, not visually read: 4385941 bytes, SHA-256 `86068c3ac3705b112ceae30e5bad401cc9bd02affa18eade7de4286231407c38`.

The full extracted text was available; I read the relevant statements, definitions, context, and proofs, not just a search snippet. Precisely: text lines 1–126, 220–287, 521–558, 641–739, and 760–1266, including Theorem 0.2; Definitions 2.1, 3.1, 4.1–4.3, and 5.4; the normal-crossing theorem and proof in section 4; Corollary 4.9 and proof; and section 5 through the proof of rectilinearization. Some preliminary material within those ranges is ancillary. I also used a local string search to locate these passages. No copy of the paper or its full extracted text is included in this review packet.

Unavoidable provenance/label exposure: the allowed proof calls its forward argument a reconstruction of C095 `an:cfie`, mentions historical numerical enclosures and an old inverse/winding/interval payload, and says certain source passages had been read. The allowed manifests identify author-C source filenames, a lead radial-check filename, and metadata fields `service_submitted:false` and `verdicts_included:false`. I did not follow those historical filenames, rely on those author assertions, or read a service return. The mathematical argument for the forward map and radial facts was reconstructed from the submitted proof itself. The public paper contains historical attribution and theorem labels; they are source identification, not project verdicts or acceptance premises.

I did not read author RESULT, lead RESULT, any prior/current reviewer report, service verdict/return, other task history, control state, or memory. One directory-name listing revealed only the names `authors`, `evidence`, `lead`, and `submission01`. No file in those other directories was read, except the expressly allowed primary-source text and the PDF hash. No public query or upload occurred.

## 1. Radial construction, signs, and every denominator

References: proof lines 46–116.

The radial estimates are justified for fixed positive radii and, where used for differentiation, compact complex neighborhoods avoiding zero. In the irregular Frobenius series the ratio of consecutive absolute terms is

`|r|^2 / (2 m |2m-2l-1|)`.

For l>=1 the denominator factor `m|2m-2l-1|` is at least l. The regular series has the stated stronger denominator bound. Thus the geometric remainder and its differentiated version give relative O(1/l) errors. The given l=0 normalization and recurrence fix the irregular solution, without adding a regular solution. Factorially small j_l/y_l then gives the Hankel quotient and logarithmic derivative. These estimates are asymptotic inequalities, not numerical observations or a finite-mode certificate. The Wronskian at real positive radii excludes zero Hankel denominators at every degree, including the low degrees outside the asymptotic argument.

For an independent determinant check set `A(r)=15-6r^2`, `B(r)=r^3-15r`. With b-a=2*pi the sine and cosine at a and b agree, and

`a^4 b^4 phi_3(b) = A(b) B(a) - B(b) A(a)`

`= -(b-a) [15(a^2+b^2)-75ab-225-6a^2b^2]`.

Since ab=T and `(b-a)^2=4*pi^2`, the bracket is `-3(2T^2+15T+75-20*pi^2)`. The specified positive root T annihilates it. The degree-zero determinant vanishes separately by the period 2*pi. No claim about exclusivity or simplicity of these shell modes enters this calculation or the later proof.

With `j_l y_l' - j_l' y_l = r^(-2)`, differentiation of the submitted definition gives `phi_l'(a)=-a^(-2)=gamma`. For either seed degree, the nonzero real proportionality factor E_l between `(j_l,y_l)` at a and b gives `phi_l'(b)=-1/(b^2 E_l)`. In degree zero, `H_0=-i exp(ir)/r` and E_0=a/b; hence `alpha0=-1/(ab)`. These are derivatives in increasing r, namely the outward normal of the respective material sphere. The outward normal of the annular fluid at its inner boundary would have the opposite sign, but it is not the derivative used in the graph pullback. There is no unnoticed switch of convention.

Expanding `-i H_l(a) j_l + i j_l(a) H_l` gives exactly phi_l. Thus the specified entire incident modes plus outgoing Hankel modes give U0, including both complete boundary zeros. The singularity of the Hankel terms is at the origin, inside A. The real positive-frequency exterior Dirichlet uniqueness used here applies to the full connected exterior with outgoing scattered field, not to a radiating total incident field.

All potentially dividing quantities are accounted for:

* a,b are positive and finite; gamma and alpha0 are nonzero; v=1/10.
* Every H_l(a), and in particular those defining E_l, is nonzero by the real Wronskian. E_0 and E_3 are real and nonzero at the double-zero seed. Thus beta0 is real and nonzero.
* For j=1,2, the imaginary part of `H_j(b) conjugate(H_j(a))`, after removing the nonzero factor 1/(ab), is respectively `(a-b)/(ab)` and `3(a-b)(ab+3)/(a^2 b^2)`. Direct multiplication of the displayed Hankel expressions gives those signs. Neither vanishes.
* More explicitly, `j_j(b)-E_j j_j(a)=i phi_j(b)/H_j(a)`, and the preceding imaginary part is `-phi_j(b)`. This proves that both Q_j denominators are nonzero, including the possibility that a j_j(a) itself vanishes.
* The real-component maps later divide only by `zeta-conjugate(zeta)=2iv`; the scalar root step divides only by alpha0. There is no division by the angular normal q_b, a presumed shell gap, or a real-wall inverse.

## 2. The actual forward solution and finite-parameter analyticity

References: proof lines 118–146 and 251–275.

The scattered field is always the exterior-A outgoing solution with the actual changing entire source. It is not an independently assigned two-phase field. The combined potential used to construct it has operator `T_r=1/2+K_r-i V_r`, with material-outward normal. At the sphere its complete harmonic eigenvalues are `i a^2 H_l(a)(j_l'(a)-i j_l(a))`. The sign agrees with the exterior double-layer trace: its coefficient is `i a^2 H_l(a)j_l'(a)` and the single-layer coefficient is `i a^2 H_l(a)j_l(a)`.

No eigenvalue is zero: j_l and j_l' cannot both vanish at positive a, and H_l(a) is nonzero. The radial estimates give `tau_l=(l-i a)/(2l+1)+O(1/l)` at the level needed here, in particular convergence to 1/2. Together with the finitely many nonzero low coefficients this proves bounded inversion on the entire L2 space. It is the ordinary complex forward Dirichlet inverse; it is not a bounded inverse for real geometry matching.

For complexified nearby graphs the submitted tangency cancellation bounds the double-layer numerator by the square of angular separation. Both pulled kernels are therefore integrably weakly singular, uniformly in a complex parameter neighborhood. The Schur estimates control the operator difference and the removal of a diagonal strip. Analyticity of the cutoff kernels and uniform operator-norm convergence justify holomorphic dependence of the full operator. The Neumann inverse is then legitimate. The source traces are holomorphic in all finite coordinates. Separated layer evaluation near b has no singular kernel and is jointly analytic in observation coordinates and those parameters.

The foundational Green trace/jump identities and exterior uniqueness are used with smooth closed material surfaces, positive real wavenumber, the outgoing fundamental solution, and the connected actual exterior. No interior eigenvalue simplicity is presumed. The proof explicitly establishes the near-sphere forward inverse instead of invoking a prior certificate or an unproved inverse for the matching problem.

If F=0, the same outgoing w restricted to the exterior of B solves B's Dirichlet problem. In particular, the fluid annulus B minus closure(A) belongs to the inner obstacle's physical exterior; the proof uses that field there. It never evaluates an exterior-B solution inside B.

## 3. Source derivatives and one-sided inner-wall jets

References: proof lines 148–224.

The translation is exactly `exp(-iz) f(y+z e3)`. At order n it uses at most n spatial derivatives of unshifted modes of degree at most three. The recurrence for partial_3 sends degree l only to l-1 and l+1. Variation of u and chi, both real c_j controls, the phase exp(-iz), and products with the controls contribute only scalar Taylor factors and finitely many of these derivatives. Therefore H_n has finite angular support, with degree at most 3+n as claimed.

The displayed derivative of g is the full product/chain derivative of `(1-t)H+t p`; it includes `t'(p-H)`, every z/lambda/c derivative, and the factor 1-t. The center response is not promoted to an independent control. At the first nonzero t coefficient `kappa s^m`, one has `g_m=kappa p` plus finitely many regular modes, including `-kappa H_0`. For n<m the incident coefficients remain finite angular sums. The identity relating dz/dt to the center coordinate is used only where t' is nonzero; an analytic t positive to the right of zero has positive leading coefficient and positive derivative for sufficiently small positive s.

The C3b fluid-collar argument addresses the main danger of a formal shape expansion. Choose a fixed R=a+d above every nearby inner graph and below the outer wall. The trace on R comes from a genuinely separated layer potential and is analytic in every fixed angular Sobolev space. The map `Psi_s(r,theta)=(r+chi(r)rho_A(s,theta))theta` carries the reference one-sided collar onto the actual fluid collar and is the identity near R. Thus the pulled unknown is evaluated only where its physical field exists.

For zero Dirichlet tests on a<r<R, the substitution w=rv gives the displayed radial energy identity: the boundary term vanishes at both ends. Poincare on an interval of length d implies a lower bound `(pi/d)^2` for the Dirichlet Laplacian. Since d<pi/2, `-Delta-1` is coercive. This is a deliberately thin auxiliary collar, not the potentially resonant shell between the two walls.

The spherical rotations commute with the reference operator and are tangent to both ends. Their energy/difference-quotient bounds, followed by the radial equation, give the stated Sobolev regularity estimates. After lifting the analytic trace at R, the pulled operator is a small perturbation between the fixed Sobolev spaces. A Neumann inverse supplies the needed finite-order analytic dependence. The neighborhood may shrink with the regularity order; the induction requires no common analytic radius for all orders.

On each compact subset of r>a the Eulerian coefficients are derivatives of the actual field for small s. Comparing them with the pulled coefficients gives C3b.1. Starting from U0, this identity extends each new coefficient smoothly to r=a from the fluid side using previously established derivatives. Taking the trace yields recurrence (4), including all factorials for coefficients rather than raw derivatives. This does not assume that the nonzero-s physical field exists on the old wall when it lies inside the changed solid. At b the entire neighborhood is common fluid, so the analogous pullback is ordinary differentiation there. Outside a fixed enclosing sphere, differentiating the full outgoing expansion preserves outgoingness of U_n-g_n.

## 4. Eliminating an unrestricted smooth outer wall

References: proof lines 243–275.

For real parameters the scalar maps in O1 are exactly `R f=Re(f)-(u/v)Im(f)` and `S f=Im(f)/v`; hence `f=R f+zeta S f`. Removing the prescribed phase for this calculation does not add an incident phase control. At the seed `R(e^(-i chi)U0)=phi0(r)`, whose derivative at b is the constant alpha0, uniformly in theta.

The actual field near b is jointly analytic in finite parameters and observation coordinates. The real-linear conjugation in R,S is complexified through the coefficient series, as the proof states, so it does not turn the parameter dependence into an antiholomorphic assertion. A sufficiently small complex neighborhood supports the given uniform scalar contraction. Finitely many sphere charts yield a jointly analytic root r_eta and a common strip where it is unique.

This uniqueness concerns every real radius in the strip at every angle, not merely analytic trial surfaces. Consequently any smooth nearby full zero wall, however many angular modes it contains, must equal r_eta. A C2-small graph is inside that strip after shrinking delta_N; no bound on its higher derivatives is needed for this conclusion. The root r_eta generally has infinitely many harmonics, and none is projected away.

The remaining Z is real analytic into real L2. Its squared norm is a continuous real quadratic polynomial composed with an analytic map. It is therefore one real analytic scalar J. Since the trace is smooth, J=0 is equivalent to the full pointwise residual being zero. This does not infer analyticity of a scalar infinite sum from unrelated modewise radii of convergence: the uniform analytic field/root construction supplies the Hilbert-valued analyticity first.

## 5. Finite inner jets and the complete infinite plane tail

References: proof lines 277–342.

The plane response U_p is the actual inner-ball solution: each incident coefficient `(2l+1)i^l j_l` is supplemented by `-(2l+1)i^l j_l(a)H_l/H_l(a)`. It has zero full trace at a and the required outgoing scattered part. At b, set `A_l=b^l/(2l-1)!!`. The radial estimates yield `F_l=i^l A_l(1+O(1/l))`; the scattered-to-regular ratio is exponentially small like `(a/b)^(2l+1)`. Fixed-r convergence and derivatives follow from the same factorial estimates, so the complete harmonic expansion and multiplication by P3 are legitimate.

P3 multiplication shifts degree by precisely the possible offsets -3,-1,+1,+3 (with absent negative indices). The coefficient feeding degree l from l-3 tends to 5/16, from the ratio of the leading Legendre coefficients. Its other coefficients are bounded by repeated use of the three-term recurrence. Relative to A_(l-3), the terms A_(l-1), A_l, A_(l+1), A_(l+3) are respectively of orders l^(-2), l^(-3), l^(-4), l^(-6). This gives the stated dominant phase term with `C=e^(-i chi) beta0 conjugate(zeta)`, which cannot vanish because beta0 is real nonzero and v is fixed nonzero.

Among Re(C) and Im(C), at least one has absolute value at least |C|/sqrt(2). Choosing the corresponding residue class modulo four makes the leading imaginary factor stay bounded away from zero. The relative remainder tends to zero along that infinite class. Thus infinitely many phase coefficients are nonzero. This is a genuine full-tail argument, independent of the unknown finite low-degree spectrum or any sampled coefficients.

At every order below the first active plane order m, the inner boundary recurrence involves only finite products of finite spherical harmonic sums and radial derivatives of earlier U_j. This includes all azimuthal orders; products preserve finiteness without preserving a fixed cutoff. Since every H_l(a) is nonzero, the complete outgoing spherical solver then gives finite angular U_n. The degrees may increase with n and N; no uniform angular cutoff is used.

Independently, differentiating the exact R-root equation determines each lower outer coefficient through multiplication by the constant alpha0. All other factors at that order are finite angular sums already obtained. Hence those lower outer jets are finite, although the full graph is unrestricted. At order m the inner trace remains finite and `U_m=kappa U_p+V_m` with V_m finite angular follows from outgoing uniqueness. The entire outer equation is therefore O7: `kappa U_p(b)+q_b h_m+G_m=0`, where h_m is an arbitrary real angular function and G_m is finite angular.

Taking the imaginary part after multiplication by conjugate(q_b) annihilates h_m pointwise, regardless of its angular content. The G_m term stays finite angular, since q_b has only degrees zero and three. It cannot cancel the infinite phase tail just established. This excludes every analytic positive-t exact-state arc, including one in which plane activation is delayed to arbitrarily large finite m.

A wording point, not a gap: the phrase “All l occur” at line 295 must mean that all degrees are retained in the expansion, not that every F_l is nonzero. In fact F_0 and F_3 vanish at the seed shell radii. The proof only needs the sufficiently large degrees and establishes their relevant infinite phase tail explicitly. No claim of low-degree nonvanishing is used.

## 6. Primary theorem and the zero-set-to-arc deduction

Reference: proof lines 226–241; allowed primary source as bound above.

The imported result is Edward Bierstone and Pierre D. Milman, *Semianalytic and subanalytic sets*, Publications Mathematiques de l'IHES 67 (1988), 5–42, DOI 10.1007/BF02699126; paper_id=PMIHES_1988__67__5_0; theorem_id=Theorem 0.2; arXiv id not applicable. The source defines semianalytic sets locally by finitely many real analytic sign/equality conditions and Boolean operations. Subanalyticity is local projection of a relatively compact semianalytic set. A coordinate quadrant fixes every coordinate as zero, strictly positive, or strictly negative.

In the form needed here, Theorem 0.2 states: for a subanalytic subset X of a real analytic manifold M of pure finite dimension m, and compact K in M, finitely many real analytic maps from R^m to M have compact subsets whose images cover a neighborhood of K; the inverse image of X under each map is a union of coordinate quadrants. Neither X being closed nor X being pure dimensional is an assumption. Pure dimension applies to M.

I read the source's proof, including its analytic normal-crossing support. The rectilinearization proof expresses a subanalytic set locally as a finite union of differences of closed subanalytic sets, uses their continuous subanalytic distance functions, makes those functions analytic on a proper surjective analytic parametrization, and obtains normal crossings. Coordinate zero/nonzero conditions then give quadrants. The preceding normal-crossing theorem treats a nonidentically-zero analytic function componentwise, with dimension induction, Weierstrass preparation, and smooth-center blowings-up. This is not an infinite-dimensional wall-space theorem, nor does its statement require a nonsingular zero or a regular zero branch. The hypotheses actually imported in C5 match the primary statement.

Here the ambient parameter dimension is `(N+1)^2+6`: real inner coefficients, t, z, two c coordinates, and two local lambda coordinates. After O1, `S={J=0,t>0}` is semianalytic in an open finite-dimensional parameter chart. Thus the primary result applies to K consisting of the seed point. There are no infinitely many residual equalities to handle separately: the analytic scalar J encodes them exactly.

The compact lifts in C5 are essential and are correctly used. A convergent sequence in S has a subsequence lifted into one compact L_i and one of the finitely many coordinate quadrants. Its lifted limit maps to the seed. A line segment from that limit toward a point of the quadrant stays in the quadrant for small positive segment parameter, including its zero-coordinate constraints. Composing with the analytic map gives an arc analytic at the endpoint. Its t-coordinate is positive to the right and zero at the endpoint, so it has a finite first nonzero Taylor coefficient. This contradicts O3.

In particular, nothing assumes that a given accumulating sequence lies on a previously chosen branch, has a power-law rate, or fails to be flat. Even a sequence or smooth path with t decaying faster than every power would produce a different analytic arc by this exact zero-set theorem. It is this step that converts the jet obstruction into a neighborhood exclusion.

## 7. Uniform lambda, geometry, and original coordinates

References: theorem statement and proof lines 350–406.

The formulas extend analytically in u to an open interval around each endpoint of its specified closed interval, and chi is treated in ordinary local charts on the circle. The arc obstruction uses real u and fixed nonzero v, not an interior-only property of the u interval. Thus endpoint seeds cause no boundary-manifold defect in the local analytic argument. Equivalently, interval restrictions could be retained as semianalytic inequalities, but no such additional argument is needed in this frozen proof.

At each seed, a sequence of arbitrarily close positive-t exact zeros would contradict the argument above. Hence it has a genuine open exclusion neighborhood in the finite parameter chart. The seed cylinder is compact; the finitely covered union contains a tube around it. Simultaneously choosing a common outer-root strip gives one sufficiently small delta_N. In the finite-dimensional V_N, the specified fixed C2 norm controls the coefficients and the sup norm up to fixed constants, which can be absorbed when delta_N is reduced. This argument asserts existence, not a computed lower bound, nor a bound uniform in N.

For sufficiently small delta_N, the radial boundaries are positive smooth embedded spheres, with closure(A) strictly inside B and positive separation. Their interiors are smooth ball-like simply connected materials and their full exteriors are connected. No shared wall or thin connecting material has been introduced. If one wants an interior smooth parametrization rather than just the boundary embedding, the radial deformation can be made the identity near the origin; there is no need to regard the raw angle-dependent radial scaling as differentiable at zero. Restricting the allowed inner graphs by barycenter centering merely restricts a class already excluded.

Finally `y=k O^T x` gives `y_3=k d.dot(x)` and transforms `Delta_x+k^2` to `k^2(Delta_y+1)`. The scattered radiation condition is preserved by the rotation and positive scaling. Both complete zero traces and the nesting/separation are preserved. The coefficient of the original fixed plane stays exactly t. This is a coordinate normalization of the specified source family, not a change in the physical wavenumber, incidence direction, or plane amplitude.

## Findings, limitations, and reproducibility

First unsupported implication: none found in the frozen proof. No mathematical correction is required for the scoped statement. The harmless low-mode wording issue identified above is not used as a premise. I have not found a counterexample to the statement, and this assessment should not be interpreted as a claim about unreviewed wider targets.

The local contribution is the combination of an exact scalar elimination of every smooth nearby outer wall, finite angular support at every pre-plane inner jet, and an unavoidable infinite phase tail at the first active plane order. Finite-dimensional analyticity then makes that obstruction a nonlinear local exclusion of all accumulating exact states. It gives no quantitative conditioning, no right inverse or forcing-cost estimate, no global exclusion of ball-like alternatives, and no conclusion for arbitrary inner angular graphs or t=1.

To reproduce this review, hash the four frozen files and the two allowed source files; compare the theorem statement bodies; read the proof in full; check the displayed exact determinant and denominator identities; and follow the chain R -> C1/C2 -> C3/C3b -> O1/O2/O3 -> C5 -> final compactness argument with the primary theorem's actual definitions. No numerical approximation, scattering solver, optimization, spectrum scan, installation, source-assembly replay, or formalization is required. The only machine checks performed were local reads, text equality, path existence/directory-name checks, and SHA-256 hashing. The algebra in this report was reconstructed symbolically by hand; no algebra program or numerical output is being claimed.

All owned inspection requests had returned before this report was written. No asynchronous task, descendant, external service request, or global queue inspection was started. Hidden global queues are UNKNOWN. No Goal, Git, account, configuration, canonical-state, or frozen-packet change was made. Writes are confined to the expressly requested workspace-relative `reviews/R2` directory. Evidence and checksum files record the final local bindings and request state; they are not service verdicts. Initial statement-body comparison timestamp: 2026-10-02T20:29:16.8082966Z.

Terminal verdict for the scoped frozen mathematical statement: **PROVED**.
