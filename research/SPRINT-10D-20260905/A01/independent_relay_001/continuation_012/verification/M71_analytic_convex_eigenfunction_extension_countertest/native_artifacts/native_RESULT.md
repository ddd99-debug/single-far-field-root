# Independent proof verification

Terminal verdict: PROVED

Run_id: 20260909T052151Z_41d1373cfb82

RH_MODE = AUDIT_RH

Verification API verdict: correct. This terminal verdict is restricted to the supplied auxiliary theorem. It is an expert proof audit, not a formal proof-assistant certificate or a canonical project-state promotion.

## Theorem and hypotheses

The exact supplied statement and complete proof, including the fresh verification boundary, are preserved in input_statement.md and input_proof.md. Fix k>0, R=pi/k and the fixed real point z=4R e3. The parameter is real and ranges over both signs on one common interval. Each finite C^m norm has its own finite constant; the nonextension conclusion concerns every nonzero parameter.

## Verification report

The entire supplied proof is correct for the stated auxiliary countertest. The simple radial zero and uniform derivative bound give a unique zero graph; analytic IFT in sphere charts and uniqueness produce joint real analyticity on a common parameter interval. Compactness bounds each fixed collection of mixed derivatives, yielding every fixed C^m estimate on that same interval with its own constant. The radial graph is the whole one-sided analytic boundary. C^2 control gives a uniformly positive Hessian for the positively homogeneous defining function away from zero; its C^1 extension at zero justifies integration across the origin and proves global strict convexity. Boundedness, exterior connectedness, topological-ball structure, and separation of the entire closure from z follow. The explicit function is analytic on a common neighborhood, vanishes on the whole boundary, and belongs to H_0^1 by normal cutoffs. Its exact PDE and u_epsilon(0)=1+epsilon/(4R) establish a nonzero weak eigenfunction at the unchanged eigenvalue k^2 after one fixed final parameter restriction. Any global smooth extension would agree with it throughout connected R^3 minus {z}, by harmonic-lift analyticity and the analytic identity theorem. The nonzero epsilon/|x-z| pole contradicts smoothness for every permitted nonzero epsilon. Direct reading of the complete C006 and C012 primary proofs confirms the bounded content comparison. No error, gap, or first unsupported mathematical implication was found. This establishes failure of the proposed general extension property, without providing a physical plane-wave scattering counterexample, a broader novelty claim, or a solution of the original problem.

## Sequential deductions

### Statement: hypotheses and quantifiers

- k>0 is fixed, so R=pi/k>0 and z=4R e3 is a fixed exterior candidate point. All choices may depend on this fixed k and z.
- epsilon ranges over both signs on one final open interval; nonextension excludes epsilon=0 only.
- The C^m estimate quantifies separately over each finite m with one common interval and different finite constants.
- The constructed object is exactly the solid radial domain and the prescribed real function, not a surrogate or physical scattering field.

Critical errors: none. Gaps: none.

### Section 1: removable value, analyticity, and equations

- The displayed series is the sin(t)/t series with t²=k²|x|², converges on compact subsets with all derivatives, and proves real analyticity including x=0.
- For r>0, (r f(r))''+k² r f(r)=0, equivalently f''+2f'/r+k²f=0. Analytic continuity extends the equation through 0.
- For rho>0, (rho cos(k rho)/rho)''+k² cos(k rho)=0, giving the translated radial Helmholtz equation for v.
- |x-z| is positive and real analytic locally away from z, as is its square root expression; cos(k rho)/rho is therefore analytic there.
- Distance from z to the closed ball of radius 3R/2 is 5R/2>0, so both terms are analytic on a fixed neighborhood of that closed ball.

Critical errors: none. Gaps: none.

### Section 1: simple root and uniform annulus

- f(R)=0 and f'(R)=(kR cos(kR)-sin(kR))/(kR²)=-1/R.
- Continuity of f' supplies eta in (0,R/4) with f'<=-1/(2R) on the closed annulus. Integration from R gives f(R-eta)>=eta/(2R)>0 and f(R+eta)<=-eta/(2R)<0.
- On the compact annulus times S², v(r theta) and its r derivative have finite suprema M0,M1, as z is outside the annulus.
- Choosing a positive parameter bound so |epsilon| M0 is smaller than the endpoint sign margins and |epsilon| M1<1/(4R) proves the signs and derivative bound uniformly. Zero suprema require no restriction.

Critical errors: none. Gaps: none.

### Section 1: existence, uniqueness, and all-chart analytic IFT

- For every allowed epsilon and theta, continuity and endpoint signs give a root strictly inside the annulus; strict monotonicity makes it unique.
- B is jointly real analytic in epsilon,r and local analytic coordinates on S². Its scalar r derivative is uniformly nonzero at every root, meeting the exact analytic IFT hypothesis.
- Take strict estimates on an open parameter interval larger than a closed working interval. IFT supplies analytic local roots throughout the larger interval times the sphere; overlapping roots coincide by the already established annulus uniqueness.
- The analytic manifold formulation supplies charts at every point, including spherical coordinate poles; no global angular coordinate or division by a spherical harmonic is used.
- At epsilon=0, uniqueness and f(R)=0 force r_0(theta)=R, and all radii stay between R-eta and R+eta.

Critical errors: none. Gaps: none.

### Section 1: a single interval and every fixed C^m bound

- Choose once a closed parameter interval in the open analytic parameter interval. On its product with S², joint smoothness bounds every particular finite collection of mixed derivatives.
- A finite collection of sphere charts with compact coordinate subsets, or intrinsic covariant derivatives, makes these bounds legitimate C^m bounds, including chart boundaries.
- For each m, C_m=sup_{epsilon in the fixed compact interval} ||partial_epsilon r_epsilon||_C^m is finite. Integrating partial_epsilon r from 0 gives ||r_epsilon-R||_C^m<=C_m |epsilon|.
- There is no intersection of m-dependent existence intervals: all derivatives already exist on the same open neighborhood of one compact product. Subsequent fixed interval reductions preserve all these estimates.
- No uniform bound over m or bound in an unspecified all-orders norm is inferred.

Critical errors: none. Gaps: none.

### Section 2: embedding and complete radial boundary

- For F(theta)=r(theta)theta, dF_theta(xi)=r(theta)xi+dr_theta(xi)theta. Since xi is tangent to S², the two displayed components are orthogonal and r>0 makes dF injective.
- Positive radii make F globally injective; a continuous injective immersion of compact S² into Hausdorff R³ is an embedding.
- The continuous radial inequality gives interior points exactly below r(theta), exterior points above it, and boundary points exactly at equality. The origin lies in B_(R-eta) and is interior.
- Omega contains B_(R-eta) and is contained in B_(R+eta). Its closure is bounded and has distance at least 4R-(R+eta)>0 from z; the full closure, not merely the boundary, avoids z.

Critical errors: none. Gaps: none.

### Section 2: whole one-sided analytic hypersurface

- Near each boundary point x!=0, x->|x| and x->x/|x| are real analytic, hence B(epsilon,|x|,x/|x|) is a real analytic defining function.
- Its directional derivative in the radial unit direction is partial_r B<0 at the boundary, so its gradient does not vanish.
- Inside the annulus, strict radial monotonicity implies B>0 precisely on the radial inner side of the zero graph. Thus Omega is locally one side of the regular analytic hypersurface at every boundary point.
- No analyticity of polar coordinates at the origin is needed for this boundary claim.

Critical errors: none. Gaps: none.

### Section 2: Hessian control away from the origin

- p(x)=|x|² a(theta), a(theta)=r(theta)^(-2), is C-infinity away from 0 and positively homogeneous of degree two. p_0(x)=|x|²/R².
- On a fixed positive-radius C² neighborhood, r->r^(-2) is continuous in C². Differentiation of |x|² a(x/|x|) twice uses only angular derivatives of a of order at most two, with uniformly bounded coefficients on |x|=1.
- Therefore ||Hess p_epsilon-2R^(-2)I||_op on the unit sphere tends uniformly to zero as epsilon->0. A single epsilon reduction gives Hess p>=R^(-2)I there.
- Positive scaling homogeneity gives Hess p(t x)=Hess p(x) for t>0. Every nonzero x is a positive multiple of its unit direction, so the bound holds for every x!=0; evenness of p is not required.

Critical errors: none. Gaps: none.

### Section 2: origin and strong global convexity

- Bounded a and its first angular derivatives imply p=O(|x|²), hence differentiability at 0 with derivative 0, and grad p=O(|x|), hence continuity of the gradient through 0.
- For a segment x+t(y-x), its restriction g(t)=p(x+t(y-x)) is C¹, and C² away from at most one value where the segment meets 0. On those open pieces g''>=R^(-2)|y-x|².
- Integrating g'' on each piece and taking limits at the exceptional point is valid by continuity of g'. Consequently g(1)>=g(0)+g'(0)+(1/(2R²))|y-x|², including segments through 0.
- Equivalently p(x)-|x|²/(2R²) is convex on every line and thus globally convex. The set {p<1}=Omega is strongly convex; for distinct closure points every proper convex combination has p<1.

Critical errors: none. Gaps: none.

### Section 2: strict boundary curvature, exterior, and topology

- Euler's identity gives grad p(x) dot x=2p(x)=2 on the boundary, so the level is regular. With outward normal grad p/|grad p|, the second fundamental form is Hess p restricted to tangent vectors divided by |grad p|; it is positive definite.
- Thus both strict set convexity and positive definite boundary curvature hold, covering the usual strict convexity meanings.
- Every point in R³ minus closure(Omega) can move outward along its ray without entering closure(Omega). For any two points choose a sphere larger than both radii and R+eta, join along rays and a sphere path. For the alternative convention R³ minus Omega, the same argument includes boundary starting points.
- The map s theta -> s r(theta)theta, s in [0,1], extended by 0 at 0, has a continuous inverse with radius |x|/r(x/|x|); bounded positive radii ensure continuity at 0. It is a homeomorphism from the closed unit ball onto closure(Omega).
- Only one fixed C² restriction is needed for all geometry, compatible with all fixed C^m estimates.

Critical errors: none. Gaps: none.

### Section 3: analytic neighborhood and exact whole-boundary zero

- The root defining r_epsilon is an exact zero of B, so u_epsilon vanishes on every boundary point, not just selected charts or in a residual sense.
- All final domains lie in B_(R+eta), eta<R/4; the fixed open ball B_(3R/2) contains all their closures and excludes the singularity. u_epsilon is analytic on that common neighborhood.
- The PDE already proved in Section 1 therefore holds classically throughout each domain and near its closure.

Critical errors: none. Gaps: none.

### Section 3: H_0^1 and weak eigenfunction status

- On the bounded smooth domain u and its first derivatives are bounded, so u belongs to H¹. Its classical whole-boundary value gives zero trace.
- To check the stated normal-cutoff justification: in a smooth collar with inward distance t, u(y,t)=t a(y,t) with smooth bounded a. Choose a smooth cutoff vanishing for t<=delta and equal to 1 for t>=2delta.
- The difference between u and its cutoff is supported in a collar of volume O(delta), with function O(delta), bounded gradient term from (1-cutoff)grad u, and bounded term u grad cutoff because |grad cutoff|=O(delta^-1). Therefore convergence holds in H¹, proving u in H_0¹ via interior smooth compact support.
- For every compactly supported smooth test function, integration by parts gives integral grad u dot grad phi = k² integral u phi. H_0¹ density extends this equality to all H_0¹ tests. Thus it is exactly a weak Dirichlet eigenfunction at k², once nonzero.

Critical errors: none. Gaps: none.

### Section 3: nontriviality and final interval

- z has radius 4R and 4kR=4pi, so v(0)=cos(4pi)/(4R)=1/(4R). Hence u_epsilon(0)=1+epsilon/(4R).
- A final fixed restriction epsilon_0<=2R, together with earlier restrictions, gives |u_epsilon(0)|>=1/2 for every parameter in the interval. The origin is an interior point, proving nontriviality.
- A finite number of fixed restrictions on epsilon leaves a positive common interval for all preceding claims and every m estimate; no parameter-dependent eigenvalue has replaced k².

Critical errors: none. Gaps: none.

### Section 4: analyticity of a hypothetical global extension

- Fix any one epsilon with 0<|epsilon|<epsilon_0, and suppose E is globally C-infinity, solves the same equation, and equals u on the specified domain.
- D=R³ minus {z} is a connected open set containing Omega. w=E-u is C-infinity and solves (Delta+k²)w=0 on D.
- For W(x,t)=exp(kt)w(x), Delta_(x,t)W=exp(kt)(Delta_x w+k²w)=0 on D times R. Harmonic functions are real analytic there, and restriction to t=0 makes w real analytic on D. If E is complex, this applies separately to real and imaginary parts.
- The real analytic identity principle on connected D applies because w vanishes on the nonempty open Omega, so E=u on all D. No analyticity across z is assumed for u.

Critical errors: none. Gaps: none.

### Section 4: fixed real pole and every nonzero parameter

- For rho->0+, Taylor expansion gives cos(k rho)/rho = rho^-1 -(k²/2)rho+O(rho³). The other term f(|x|) is real analytic at z and bounded on a small closed ball about z.
- For the fixed nonzero epsilon, u_epsilon(x)=epsilon/rho+O(1), so its absolute value is unbounded along any approach to z. The nonzero coefficient cannot be cancelled by the bounded entire term.
- A smooth global E is continuous and bounded near z, contradicting its equality with u on the punctured neighborhood.
- The argument applies independently to every nonzero epsilon in the common interval. epsilon=0 is deliberately excluded, as f itself is an entire extension.

Critical errors: none. Gaps: none.

### Section 5: mathematical generalization and physical scope

- The geometry and PDE steps give examples in the exact proposed class of bounded strictly convex analytic topological balls, with complete zero boundary and a nonzero fixed-eigenvalue Dirichlet eigenfunction having no global smooth extension.
- For every fixed m and tolerance delta>0, the estimate C_m |epsilon| yields sufficiently small nonzero examples within that C^m tolerance. The same family converges in every fixed C^m topology; no all-orders uniform norm is claimed.
- Therefore the universal extension assertion for arbitrary strictly convex analytic balls is false, irrespective of how an ellipsoid-only theorem is proved.
- This does not challenge local analytic continuation: the explicit field already continues to B_(3R/2), and further to R³ minus {z}.
- The exterior includes z, where the auxiliary field has a singular source. No coefficient-one incident plane plus globally source-free outgoing exterior field, same-far-field obstacle pair, or resolution of the original physical problem follows.

Critical errors: none. Gaps: none.

### Section 5: bounded prior comparison

- Read the complete C006 continuation_006/analytic_boundary_bridge/CLOSED_ZERO_SURFACE_CATALOG.md as a primary comparison document. It assumes a coefficient-one plane plus outgoing physical field, proves a finite analytic zero-surface catalog with scoped physical consequences, and contains no prescribed f+epsilon times a remote cos(k rho)/rho pole perturbation.
- Read the complete C012 continuation_012/ellipsoid_extension/PROOF.md and its exact STATEMENT.md as primary comparison documents. Its extension class is exactly global C-infinity real-space Helmholtz extension of every H_0¹ eigenfunction on every positive-semiaxis ellipsoid; it uses a commuting operator and hyperbolic continuation, and contains no explicit remote-pole perturbation construction.
- C012 Section 8 explicitly states that a general analytic elliptic solution can become singular beyond its first collar. This matches the present proof's description of the limited comparison.
- These documents were read for documentary comparison and exact background scope only; their internal native reviews, verifier outcomes, and assertions of priority were not used as premises. The present counterexample does not depend on validity of C006 or the proof of C012.
- The author's historical assertion of having read the documents is not itself a mathematical dependency; the stated content comparison has now been reproduced directly. No wider absence or priority conclusion is inferred.

Critical errors: none. Gaps: none.

## Dependency boundary and source checks

The construction uses the explicit radial Helmholtz equation, the scalar real-analytic implicit-function theorem, elementary compactness and convexity, normal cutoffs, harmonic analyticity and the real-analytic identity principle. Their exact applications appear above. There is no dependence on numerical residuals, native verdicts, multi-agent consensus, infinite separated expansions, or a formal theorem with hidden axioms.

The two cited internal complete proofs were read only for exact content comparison and background scope; copies and their originating paths are preserved. The C006 physical catalog and C012 ellipsoid-extension proof do not contain this explicit perturbation construction. No wider priority inference is made.

The background ellipsoid statement was searched first using search_arxiv_theorems. All three returned theorems were rejected as mismatched: local scattering complex deformation, inverse Maxwell uniqueness, and harmonic extension of entire boundary data respectively. A subsequent built-in web search with the same full statement found the primary lecture. PDF page 17 (handwritten page 15) announces the ellipsoid eigenfunction extension property and labels the underlying work unpublished. This is background documentation, not a full proof or a dependency of this countertest. [Primary lecture](https://www.math.ksu.edu/~pietro/Seattle19-Slides/Dima-Khavinson.pdf).

The primary PDF, relevant extracted text and rendered page are in references/. The initial web-open timeout was overcome using existing PowerShell. Existing Poppler tools were used; nothing was installed. Full structured source checks are in logs/reference_checks.jsonl.

## Independent reviews and notation

Separate gpt-6-astra / ultra geometry and PDE reviewers received bounded task packets without previous author verdicts. Their deductions were independently reconstructed by the root verifier. Details are preserved in logs/events.jsonl. Agreement is not a premise.

The homogeneity used by the supplied formula is positive homogeneity: p(t x)=t^2 p(x) for t>0. Evenness is neither asserted by its defining formula nor needed. In particular, no negative-scaling identity is used. For a(theta)=r(theta)^(-2), h=s theta+w with w tangent, the explicit Hessian formula is

    D^2 p[h,h] = 2 a |h|^2 + 2 s <grad_S a,w> + Hess_S a[w,w].

This independently confirms the uniform Hessian estimate from C^2 convergence.

## First unproved or false line

None in the supplied scoped theorem and proof. There is no first open arrow for this completed verification task.

## Scope limitations

This result concerns a prescribed real Dirichlet eigenfunction with a fixed exterior pole. It does not construct a coefficient-one plane-wave scattering field with a source-free outgoing exterior, a same-far-field obstacle pair, or a solution of the original physical problem. It does not exclude local analytic continuation or extension theorems with additional explicitly stated structure. It does not assert an all-orders norm bound or broad literature novelty. No control file, Git branch, other workspace, frozen source, publication or Goal status was changed.

## Reproducibility

Read input_statement.md and input_proof.md in their written order. The 17 sequential audit records in logs/statement_checks.jsonl reconstruct all small deductions. Recheck the explicit derivatives, annulus margins, compact-parameter IFT patching, finite-order derivative bounds, Hessian formula and integration through zero, boundary-cutoff H^1 estimates, harmonic-lift identity and pole asymptotic. No numerical calculation is a proof premise and no computational mathematical certificate is claimed.

The source manifest identifies the primary file copies used for the bounded comparison. CHECKSUMS.sha256 covers the finalized artifacts and memory snapshots below this run directory; it excludes itself and the native runtime's actively written, locked log.md. That live log is preserved and is not part of the immutable checksum set. Validate each listed SHA-256 against the corresponding relative path with Get-FileHash; verification.json was validated with validate_verification_output and persisted with write_verification_output. The memory logs are copied into logs/ for a self-contained record. Canonical state changes remain empty in STATE_DELTA.json.
