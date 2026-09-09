**Independent verification: two sound-soft balls**

Run: 20260909T033651Z_c85af2b4cc28

Terminal verdict: **PROVED**, restricted to the normalized scoped theorem. Native verdict: `correct`.

PROVED within the normalized scope. Sequential verification of the complete supplied proof, including Lemmas 1-4, Proposition 5 and Theorem 6, found no critical errors or gaps. The kernel remainder and rotation commutation justify the stated Sobolev bounds and exact Neumann inverses. Both layer equations have the correct scaling and impose exactly zero traces on both spheres while preserving the prescribed k, d, coefficient-one incidence and globally outgoing scattered field. The small-ball normal derivative, tangential C1 remainder and real-curvature cancellation give the claimed nearby negative incident-direction current. The radii and normal displacement are chosen in a valid sequential order; disjointness, analytic boundary, connected exterior and physical uniqueness follow. The real-imaginary independence proposition and its conditional multiplicity-at-least-two consequence also hold. No numerical scan is a premise, and no research-paper theorem is imported. This verification establishes the explicit two-ball result without asserting novelty of general physical backflow. It constructs neither an equal-far-field pair nor a bounded whole-zero-boundary exterior region; the original inverse problem remains unresolved.

**Task boundary and hypotheses**

RH_MODE = AUDIT_RH. Allowed history: the complete submitted statement and proof, the run-local [frozen prompt](prompt.md), AGENTS.md and the three required verifier skills. No author memory, prior candidate, prior verdict or retained smooth-cup proof was used. Secondary reviewers inherited the required gpt-6-astra / ultra configuration; no alternate model or external model dispatcher was invoked. The tools do not independently attest the provider's effective backend mapping.

Fix an arbitrary real k>0 and unit d in R3. Choose a unit e perpendicular to d. The obstacle may have disconnected boundary, but its exterior must be connected. The incident field is exactly exp(ik x·d) with coefficient one, and the scattered part must be outgoing. No numerical scan is an assumption.

Input SHA256: `3aa1ae34f8075d6a291e57f52270cb9e78f784d49f780f21ad34c327d5ec4712`.

**Conclusion and dependencies**

There exist positive a and epsilon with disjoint closed balls centered at 0 and a(e+d), such that their exact sound-soft physical total field has Im(conj(U) grad U)·d<0 on a nonempty exterior open set. Their union is bounded and open with real analytic boundary and connected exterior. The proof uses the exact unit-sphere layer, its controlled Taylor perturbation and Neumann inverse; the fixed background Green correction; the small-ball normal derivative; and the real-curvature boundary Taylor cancellation. Standard analytic continuation and outgoing spherical-wave uniqueness identify the physical field. Proposition 5 is a separate verified consequence of plane incidence and outgoingness, not a substitute for the backflow proof.

**Ordered deduction checks**

**1. Input and dependency boundary**

- The proof is nonempty, gives an analytic construction, and targets each fixed k>0 and unit d rather than changing the incident field.
- A unit e perpendicular to d exists in R3. Obstacle connectedness is explicitly not required; exterior connectedness remains required.
- Author provenance, prior search claims and floating scans are excluded from mathematical premises. No prior retained construction is needed for this verification.

Critical errors: none. Gaps: none.

**2. Lemma 1: spherical harmonic multipliers (3)**

- For r>1 the Legendre generating expansion converges uniformly in the angular variables on any region r>=1+rho.
- With the 1/(4pi) normalization, the addition theorem projects degree l with multiplier 1/(2l+1); exterior radial differentiation gives -(l+1)/(2l+1).
- The weights 2l+1 are comparable to (1+l(l+1))^(1/2), so S0 maps Hs isomorphically onto Hs+1; D0 is bounded Hs->Hs.

Critical errors: none. Gaps: none.

**3. Lemma 1: kernel remainder (1), (4) and rotation commutation**

- Taylor's remainder is t^2 q F(tq) with F entire after removing the removable singularity at zero; F and F' are uniformly bounded for |t|<=t0, q<=2.
- Chordal distance is Lipschitz in omega with tangential weak gradient norm <=1. Both the remainder kernel and its first weak omega derivative are bounded by C t^2.
- Cauchy-Schwarz and finite sphere area bound the integral operator and its weak first derivatives L2->L2, yielding L2->H1 norm O(t^2).
- Zonality implies exact equivariance under SO(3). Differentiating on smooth inputs gives X R_t f=R_t X f for every rotation generator X; products of up to s generators commute the same way.
- Combining ||R_t X^alpha f||H1 <= C t^2 ||X^alpha f||L2 for |alpha|<=s with rotation-field Sobolev norm equivalence yields Hs->Hs+1. No high pointwise derivatives of the diagonal kernel are assumed.

Critical errors: none. Gaps: none.

**4. Lemma 1: derivative remainder (2) and inverse**

- Subtracting the Laplace kernel removes the singular derivative jump; the it/(4pi) term has zero spatial derivative.
- For r down to 1 the derivative of q F(tq) is bounded because |partial_r q|<=1 and q remains bounded. Off diagonal at r=1, partial_r q=q/2.
- Dominated convergence gives a bounded zonal boundary remainder with L2 norm O(t^2). Rotation equivariance transfers this bound to Hs->Hs; the Laplace contribution already contains the exterior jump.
- S0^-1(St-S0) is O(|t|) on Hs, so the specified small-norm condition gives an exact Neumann inverse Hs+1->Hs, uniformly bounded for sufficiently small |t|.

Critical errors: none. Gaps: none.

**5. Lemma 2: exact equation and expansion (6)-(8)**

- Applying S_tau to 1+i tau(3 omega·d-1) gives 1+i tau omega·d+O_Hs+1(tau^2); the uniformly bounded exact inverse gives (6).
- The layer in (7) is outgoing, solves (Delta_y+tau^2)V=0 away from the sphere, and cancels the exact boundary trace. Under x=ay it has prescribed wavenumber k and coefficient-one incidence.
- On compact K separated from |y|=1, all needed kernel y derivatives are bounded. The O_Hs(tau^2) density error therefore contributes O_C1(K)(tau^2).
- The constant density gives 1/r; density 3 eta·d gives z/r^3; density -1 gives -1/r; the constant first-order kernel term gives 1. Thus the imaginary first-order total field is exactly B-A.

Critical errors: none. Gaps: none.

**6. Lemma 2: current calculation and choice of a (9)-(10)**

- Physical differentiation multiplies by a^-1. The real zeroth-order field makes the leading imaginary product k[A grad B-B grad A]; the -A phase contribution cancels.
- The C1 error in the physical current is O(tau^2/a)=O(k tau)=O(k^2 a), since k is fixed.
- The e component is xi z[-r^-3+3r^-5-2r^-6]=-xi z(r-1)^2(r+2)/r^6; at e+d, xi=z=1 and r=sqrt(2).
- The negative coefficient c0 is strictly positive in magnitude. Choose tau after C0 and tau0, then a=tau/k. This produces a>0 and J_V(x0)·e<0 for every prescribed k>0.

Critical errors: none. Gaps: none.

**7. Distinction from the rejected single-sphere test**

- Direct differentiation gives the displayed d component. The coefficient of c^2 is -(r-1)^2(r+2)/r^4<0 for r>1.
- The minimum over |c|<=1 is at c^2=1 and equals (r-1)^3(r+1)/r^4>0.
- The proof claims only this leading-order single-sphere conclusion, not a global exact single-sphere positivity theorem.

Critical errors: none. Gaps: none.

**8. Lemma 3: existence and smoothness of H (13)**

- Choose a closed neighborhood N separated from the fixed background sphere. The source trace Phi_k(a omega,y) is smooth jointly in omega and y on the separated compact sets.
- The already available fixed inverse S_ka^-1 solves for sigma_y; differentiating the smooth Banach-space-valued right side in y commutes with that bounded inverse.
- At x=a omega, a Phi_k(a omega,a eta) equals the unit-sphere kernel. Hence (13) has trace -S_ka sigma_y=-Phi_k(a omega,y), so G has exactly zero main-sphere trace.
- For x,y in N, the source surface is separated from x and y, giving joint smoothness of H. In x, H is homogeneous Helmholtz and outgoing. Reciprocity is not required by the ansatz.

Critical errors: none. Gaps: none.

**9. Lemma 3: exact two-boundary equation and inverse (14)-(17)**

- The ansatz has zero main-sphere trace because V and G each vanish there. Its perturbation from V is outgoing, being a compact superposition of outgoing fundamental solutions and background layers.
- On the new sphere, epsilon Phi_k(x0+epsilon omega,x0+epsilon eta) is exactly the unit-sphere kernel at k epsilon, yielding T_epsilon=S_(k epsilon)+epsilon R_epsilon with the stated normalization.
- The constant part of R_epsilon is 4pi H(x0,x0)M. Adding ik epsilon M gives beta=ik+4pi H(x0,x0). Smooth Taylor errors yield O(epsilon^2) from H in every required operator norm.
- With a,k,N fixed, T_epsilon is an O(epsilon) perturbation of S0 as Hs->Hs+1 and has an exact uniformly bounded inverse for sufficiently small epsilon.
- Substitution using degree-zero and degree-one multipliers gives mu=V0+epsilon(3g·omega-beta V0)+O_Hs(epsilon^2). Both sphere boundary conditions are solved exactly rather than asymptotically.

Critical errors: none. Gaps: none.

**10. Lemma 3: normal derivative and boundary phase (18), (11)-(12)**

- In coordinates x=x0+epsilon rho omega the free part of the epsilon-weighted layer is the unscaled unit-sphere potential. A physical normal derivative is epsilon^-1 partial_rho, giving precisely -epsilon^-1 D_(k epsilon) mu.
- The H derivative retains the prefactor -epsilon. Its kernel omega·grad_x H is uniformly smooth as epsilon tends to zero with a fixed, so N_epsilon is bounded in Hs.
- The free derivative contributes V0/epsilon+2g·omega-beta V0+O_Hs(epsilon); the derivative of V adds g·omega+O_Hs(epsilon). This proves (11), with the correct sign and coefficient 3.
- H6(S2) embeds continuously in C1, so differentiating the remainder angularly preserves O(epsilon) in C0. The physical surface gradient is epsilon^-1 times the angular gradient.
- Multiplying q conjugate by its physical surface gradient gives 3 epsilon^-2 P_omega Im(conj(V0)g) plus a uniformly O(epsilon^-1) remainder. The angularly constant beta term cannot affect the leading coefficient.

Critical errors: none. Gaps: none.

**11. Lemma 4: Dirichlet boundary Taylor expansion and normal-current cancellation**

- C3 regularity on the exterior side gives U=delta q+(delta^2/2)r+O(delta^3) and partial_nu U=q+delta r+O(delta^2) along a fixed normal segment.
- Since U has identically zero trace, its tangential Laplacian and the boundary k^2U term vanish. The Helmholtz equation therefore gives r=-h q, with real h (2/epsilon for an outward sphere normal).
- The delta term of Im(conj(U)partial_nu U) is zero. Its delta^2 coefficient is Im(conj(q)r+(1/2)conj(r)q)=(1/2)Im(conj(q)r)=0.
- The tangential gradient is delta grad_Gamma q+O(delta^2); the normal-coordinate metric correction is O(delta). Thus tangential current is delta^2 Im(conj(q)grad_Gamma q)+O(delta^3), and normal current is O(delta^3).
- After epsilon is fixed, all Taylor constants are finite even though they can depend on epsilon. A strictly negative fixed leading coefficient gives the asserted nearby sign for every sufficiently small delta>0.
- The constructed layer fields have the needed boundary regularity: sphere harmonic representations and the smooth kernel corrections with H6 densities provide more than C3 exterior-side regularity. Only finitely many Sobolev orders are needed.

Critical errors: none. Gaps: none.

**12. Proposition 5: real-imaginary independence and conditional multiplicity**

- Any nontrivial constant real linear relation between Re U and Im U is equivalent to Im(exp(-i theta) U)=0 for some real theta.
- This imaginary component solves the real constant-coefficient Helmholtz equation and is real analytic locally. Vanishing on a nonempty open set extends across the connected exterior by overlapping balls.
- For an outgoing solution outside a ball containing a bounded obstacle, the outgoing spherical-harmonic expansion (equivalently the exterior Green representation) gives u^s=O(1/r) uniformly in direction.
- Choose r_n=(theta+pi/2+2pi n)/k with n sufficiently large. These points lie in the exterior and the imaginary incident part is exactly 1, while the scattered contribution tends to zero, a contradiction.
- If both real components belong to H0^1(Omega), their Helmholtz equations in distributions extend by density to the weak Dirichlet eigenvalue identity. Their independence on the nonempty open set Omega supplies two independent real eigenfunctions.
- The statement requires a bounded Lipschitz Omega only for this conditional spectral conclusion; it neither constructs such a set nor obtains any multiplicity lower bound greater than two.

Critical errors: none. Gaps: none.

**13. Theorem 6: transverse projection and sequential radii (20)-(22)**

- Lemma 2 fixes a>0 before any small-ball constants. Since e is perpendicular to d and J·e<0, the transverse vector J_T is nonzero, hence b=|J_T|>0.
- The prescribed t is positive and satisfies tL<=b/2, including L<=0. With omega=(d+t e_T)/sqrt(1+t^2), d·P_omega J=(t^2 L-tb)/(1+t^2)<0.
- After a,J,t and omega are fixed, m=-d·P_omega J>0 is fixed. Lemma 3 supplies C1 and epsilon0 independent of epsilon, though they may depend on the fixed background.
- Each upper bound on epsilon is strictly positive (with the C1 condition vacuous if C1=0), so they can be met simultaneously. Multiplying the phase-current error by epsilon^2 gives C1 epsilon<3m/2 and yields (22).
- Apply Lemma 4 only after fixing epsilon; then choose delta sufficiently small for both the asymptotic sign and exterior geometry. Continuity gives a nonempty open exterior neighborhood with negative d-current.

Critical errors: none. Gaps: none.

**14. Theorem 6: geometry, exact physical solution and uniqueness**

- The centers are distance a sqrt(2) apart. epsilon<a(sqrt(2)-1)/4 gives strictly positive separation of the two closed balls.
- The finite union is bounded and open, and each separated sphere is real analytic. Disconnected obstacle or boundary is permitted by the statement.
- The exterior is connected: positive ball separation permits paths to be detoured on slightly enlarged, still disjoint spheres lying strictly outside the closed balls.
- Equations (7), (14) and the exact inverse in (15) give homogeneous Helmholtz away from both balls, exactly zero boundary trace on both components, and globally outgoing scattered field.
- The physical coordinate conversion preserves the originally fixed k,d and the incident coefficient one. The second correction changes only the outgoing scattered component.
- For the difference of two physical solutions, Green's identity on a truncated exterior with zero obstacle traces gives zero imaginary outer flux. Its outgoing spherical-harmonic modes each have strictly positive radial flux proportional to the squared coefficient for real k>0; orthogonality forces all coefficients to vanish.
- Real analytic continuation from outside the enclosing sphere through the connected exterior proves uniqueness. This argument does not require connected obstacle boundary or interior nonresonance.

Critical errors: none. Gaps: none.

**15. Source audit, reproduction and final scope**

- No external research-paper theorem is used as a premise. NIST links and the author's reported searches are explicitly reconnaissance for discarded scans, not dependencies of the analytic proof.
- The required reproducibility operations are exact kernel expansion, harmonic multipliers, Neumann inverses, finite derivative identities and the boundary Taylor coefficient; numerical radii or floating scans are unnecessary for the stated existential quantifiers.
- The two-ball proof establishes only unconditional pointwise forward-current failure in the specified physical class. It supplies neither an equal-far-field pair nor a bounded whole-zero-boundary exterior region and does not settle the original inverse problem.
- No novelty conclusion about general physical backflow follows merely from independence of this proof; only this supplied explicit two-ball construction is assessed.

Critical errors: none. Gaps: none.

**Reference checks**

No research-paper statement is cited as a dependency, so the conditional arXiv-first paper-verification step has no applicable input. The author's reported searches were not reused or represented as new verifier searches. All five referenced NIST pages were opened independently.

DLMF 10.47 restricts these sections to nonnegative integer n and equation 10.47.10 states the h_n^(1) identity. Equation 10.49.6 is e^(iz) times a finite inverse-power sum, with leading order z^-1 for fixed n. [NIST DLMF 10.47](https://dlmf.nist.gov/10.47), [NIST DLMF 10.49](https://dlmf.nist.gov/10.49)

For nonnegative integer n and positive real z, j_n and y_n are real and W(j_n,y_n)=z^-2. With h=j+i y, Im(conj(h)h')=z^-2. At z=kR, R^2 Im(conj(h(kR)) k h'(kR))=1/k>0. This independently confirms the radial flux sign; it is not a new hypothesis. [NIST DLMF 10.50](https://dlmf.nist.gov/10.50)

DLMF 10.53.1 gives j_n as z^n times an entire even power series. DLMF 10.60 identifies P_n as the Legendre polynomial and states restrictions for the indicated addition formulas. No such Helmholtz addition formula or large-order estimate is imported into the two-ball operator argument. [NIST DLMF 10.53](https://dlmf.nist.gov/10.53), [NIST DLMF 10.60](https://dlmf.nist.gov/10.60)

**Scope limitations and first unsupported line**

No unsupported or false line was found within the submitted scoped theorem or Proposition 5. The small-ball constants are allowed to depend on the already fixed background radius. The boundary Taylor constants are allowed to depend on the already fixed small-ball radius. Thus no joint uniform two-radius or radius-displacement limit is assumed.

The result does not assert that general physical backflow is new. It neither constructs an equal-far-field obstacle pair nor a bounded exterior region whose entire boundary is a zero set of the total field. It does not refute positivity conditional on that extra geometry, or any multiplicity bound greater than two under that extra geometry. The original inverse problem remains unresolved.

The one first open arrow for that separate original problem is: an exact common physical plane-wave field with a putative bounded zero-boundary region implies a contradiction beyond real-imaginary rank two.

**Reproduction and completion**

Read [prompt.md](prompt.md) in order and compare each displayed identity with the ordered deductions above. Reconstruct (3)-(4), substitute into the exact equations (7), (15), (18), check the finite calculations (10), (20), then the boundary Taylor coefficient. Choose a, then omega_star, then epsilon, then delta. No floating computation or numerical certificate is required for these existential quantifiers.

The root performed the complete sequential audit; two secondary audits independently checked complementary portions. Their agreement is supplementary evidence and is not a proof premise. No formalization, Lean build or axiom audit is claimed.

[verification.json](verification.json) was validated with the native schema validator and written with write_verification_output. Raw structured audit records are preserved in [audit_memory](audit_memory/). Empty failed_checks records mean no failures were detected. [STATE_DELTA.json](STATE_DELTA.json) records only the scoped local verification; it requests no canonical-state edit. [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd) shows the logical boundary. CHECKSUMS.sha256 covers the fixed input and completed audit artifacts; the controller's live log.md is excluded because it may continue to be appended.
