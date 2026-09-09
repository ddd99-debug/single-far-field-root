# Independent spectral and Cauchy audit

Run: `20260909T014255Z_a1b8a6a0cef8`.

RH_MODE: `AUDIT_RH`. Mathematical role: inherited GPT-6 Astra / ultra. Allowed history: the current submitted statement/proof, the local sequential-verification instructions, and cited mathematical primary sources. No historical verdict is a premise. This is an advisory sub-audit for the root verifier, not its final JSON or a canonical-state change.

## Boundary and hypotheses extracted before checking

Part B fixes frequency 1 and the concentric base shell between the first two positive zeros of j_1. The given real radial graph curves are jointly smooth, positive and strictly separated near zero; the complex field U is jointly smooth and Helmholtz on one fixed open neighborhood containing all closed moving shells, with base U_0=j_1(r)(theta_x+i theta_y). Both entire moving boundary traces are flat in every fixed smooth seminorm. The conclusion concerns a flat change of only five inner quadratic controls and an exact shell eigenfield, preserving all graph and field jets. It does not require a global incident/outgoing realization of the repaired eigenfield.

Parts C and D carry the binding opening convention: D_b is nonempty; A=D_b\overline{D_a} is a nonempty connected open set; obstacles are bounded and smooth, strictly nested, and their individual exteriors are connected. D_a may be empty. Frequency is fixed and positive. No nonemptiness requirement is imposed on the original fixed-plane uniqueness problem.

Dependencies outside this bounded sub-audit are the upstream all-degree base resonance classification, the general smooth exterior direct-problem theorem, and their supporting primary-source checks. Their exact needed content is identified below, so the root can combine this review with its own checks. This review does not turn those dependencies into accepted facts merely because the manuscript calls them complete.

## SPECTRAL_REPAIR_ATTACK.md, in textual order

### 1. Setting and reference maps

The prescribed reference map preserves angular direction and has radial derivative 1+O(t) uniformly on a fixed collar because both graph displacements vanish at t=0 and are smooth. Its radius stays positive. Hence it is a diffeomorphism of closed shells for sufficiently small t. Its positive Jacobian permits the stated unitary pullback. The additional five controls are finite parameters and can be restricted to the same neighborhood. Compactness of the base closed shell inside the given open neighborhood supplies room for the corrected shells as well, after shrinking parameters. This uses the fixed-neighborhood hypothesis materially.

### 2. Spectral dependencies and base multiplicity

The exact required upstream statement is Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a) nonzero for every l except 1, with j_1(a)=j_1(b)=0 and y_1(a) nonzero. Separation then forces, at frequency 1, zero coefficients for every nonresonant angular degree. In degree 1 the inner Dirichlet condition forces the y coefficient to vanish and leaves exactly one radial j_1 solution for each of the three real degree-one harmonics. Thus the real eigenspace has dimension three. The displayed normalizing c is positive because j_1 is not identically zero on the shell. No finite numerical truncation is sufficient for this assertion; root's all-degree check is required.

The bounded smooth Dirichlet Laplacian has the common regularity domain H^2 intersect H^1_0, compact resolvent and smooth eigenfunctions. The manuscript expressly does not apply Haddad–Montenegro's simple-root eigenbranch theorem to a maintained double eigenvalue; its own cluster proof must carry that work. That distinction is valid.

### lem:smooth_cluster — common domain and contour projection

Unitary pullback by multiplication with J^(1/2) and composition with T maps H^2 intersect H^1_0 to the fixed domain. Smoothness and invertibility of T give smooth differential coefficients as maps H^2 to L^2. For z on a compact contour avoiding the base spectrum, the base resolvent is bounded L^2 to H^2 intersect H^1_0. The small operator perturbation from H^2 to L^2 and its Neumann series give one common contour in the perturbed resolvent set and smooth resolvents. Their contour integral is a smooth projection. Self-adjointness makes it orthogonal; reality of the differential operator and the real enclosed cluster makes it preserve real functions. Norm closeness below one preserves its rank three.

The repeated-resolvent formula is correct:

    P = (2 pi i)^(-1) integral (z-c_0)^(N-1) (z-L)^(-N) dz.

For an enclosed scalar eigenvalue lambda, its residue is the (N-1)-st derivative of (z-c_0)^(N-1) at lambda divided by (N-1)!, exactly 1. For an excluded eigenvalue it is zero. This remains true for every scalar c_0, including values inside the contour. It is a scalar polynomial weight, not an inverse factor. Self-adjointness supplies the spectral decomposition, so there are no Jordan blocks to handle. Dirichlet elliptic estimates make repeated resolvents smoothing to arbitrarily high fixed Sobolev order. A single L^2 spectral neighborhood suffices; higher-order estimates and parameter derivatives use uniform smooth coefficient bounds on compact parameter subsets, with constants depending on the chosen order. The proof does not require shrinking to a different interval for every Sobolev order.

Applying P to the base real basis gives a nondegenerate Gram matrix close to identity. Its smooth positive inverse square root constructs the claimed smooth real orthonormal frame. This does not differentiate individually ordered eigenvalues.

### lem:smooth_cluster — Hadamard derivative

At the base all frame vectors solve (-Delta-1)phi_i=0 and vanish on the boundary. Differentiating the moving zero trace gives Eulerian boundary data u_i'=-h partial_nu phi_i. Integration by parts of each of the two interior differentiated bilinear terms yields its boundary product u_i' partial_nu phi_j or u_j' partial_nu phi_i. The moving integration-domain term is +h partial_nu phi_i partial_nu phi_j, since all tangential derivatives and boundary values vanish. The sum is therefore minus one copy of that product, as stated. Frame rotation contributes no separate term because the compressed L-1 vanishes identically at the base. The formula applies to the cluster frame without requiring its vectors to be individually eigenfunctions away from the base.

### lem:flat_quasimodes

The unitary pullback of U solves the transformed Helmholtz equation exactly. Its boundary trace is flat because the original trace is flat and the Jacobian factor is smooth. A fixed collar extension of its boundary values is continuous in every smooth seminorm; subtracting it gives zero-Dirichlet w_1,w_2. The subtracted function is flat, so (L_t-1)w_i is flat in each fixed Sobolev norm. Their base values are the independent x and y dipoles.

The identity used to remove the complement is valid because P commutes with L:

    (1-P)w = (L-1+P)^(-1)(1-P)(L-1)w.

On the complement the spectrum stays away from 1. On the selected cluster the eigenvalues of L-1+P equal the eigenvalues of L, which stay near 1, so this inverse is also bounded there. Its elliptic regularity and smooth parameter dependence preserve flatness in every fixed spatial norm. Thus v_i=P w_i differ flatly from w_i and remain independent. Gram–Schmidt uses smooth scalar coefficients and a positive norm bounded away from zero, preserving the property (L-1)q_i=flat for i=1,2. It need not preserve the unnormalized original fields individually; the later matrix C restores their normalization and mixing. Symmetry supplies both flat rows and columns of the compressed matrix. Completion using projected phi_z remains nondegenerate at the base.

### lem:five_controls

An inner radial displacement h corresponds to outward shell displacement -h. The shell normal derivative of the normalized base eigenfunction there is -c kappa_a theta_i. Consequently the Hadamard derivative is +c^2 a^2 kappa_a^2 integral h theta_i theta_j, including the displayed sign and physical area factor.

For B=(5M-(tr M)I)/2 one has tr B=tr M, and the fourth moment gives

    integral (theta^T B theta) theta_i theta_j
       = (4 pi/15)[(tr B)delta_ij+2B_ij]
       = (4 pi/3)M_ij.

Thus dividing h_M by gamma produces the desired matrix variation M. The five symmetric coordinate matrices for 11,22,12,13,23 give the identity on the five selected entries. Off-diagonal matrices have both symmetric entries equal to one; no factor of two is missing. These are fixed real quadratic functions, permitted to include the constant sphere component represented by theta^T I theta.

### thm:flat_spectral_repair

Projecting q_i(t) into the new cluster and taking a smooth Gram normalization produces e_i(t,eta) with e_i(t,0)=q_i(t). The five-entry map F is finite-dimensional and smooth. Its eta derivative at the origin is the computed identity because the base compressed L-1 is zero. The ordinary smooth implicit-function theorem therefore gives eta(t).

The exact integrated-derivative equation

    0=F(t,0)+[integral_0^1 D_eta F(t,s eta(t)) ds]eta(t)

has a smoothly invertible bracket near zero. It proves eta is flat, including all derivatives, without any analytic-in-t inference. Setting those five entries to zero leaves exactly diag(0,0,A_33). Since the full three-dimensional cluster is invariant under L, e_1 and e_2 are actual eigenvectors, rather than just zero Rayleigh quotients. Including entries 13 and 23 is essential and has been done.

The projected unnormalized v_i admit the stated smooth invertible real 2 by 2 coefficient matrix C in q_1,q_2. Replacing q by e and undoing the corrected unitary map yields exact eigenfunctions. Their difference after pullback is flat because eta is flat and all maps are smooth in every fixed Sobolev topology. The boundary lifting and complement projection errors were already flat. Multiplying or dividing the smooth Jacobian does not change this conclusion. Sobolev embedding at higher fixed orders gives preservation in all fixed smooth seminorms. Real and imaginary independence persists from the base. Positive radii, strict separation, boundedness and connected individual exteriors persist by uniform smallness.

There is no unsupported global-realization inference in this theorem: it deliberately ends at the shell eigenfield.

### 3. Scope of physical repair

The manuscript correctly separates exact bounded-shell eigenfield existence from global entire-plus-outgoing realization. The generic analytic trace counterexample is explicitly not asserted to have a second zero boundary or to disprove realization of this correlated repaired field. This paragraph introduces no additional mathematical conclusion requiring that unsupported inference.

### lem:incidence_kernel, with the binding clarification

The map from an incident v to its inner-obstacle total field restricted to A is complex linear by linearity of the direct problem. Equal far fields imply equality of the two total fields in the connected outer exterior by Rellich and unique continuation. Its outer trace is zero; its inner trace is zero by the inner sound-soft condition. Smooth regularity makes the shell restriction an H^1_0 Dirichlet eigenfunction.

If this restriction vanishes, it vanishes on the nonempty open A. Unique continuation in the connected inner exterior gives U_-=0 there. Thus the entire v is outgoing outside a ball, being the negative of the scattered field. Its imaginary whole-ball Green flux is zero. The outgoing flux identity then forces zero far field, and Rellich followed by global unique continuation gives v=0. This proves injectivity and hence finite dimensionality via the shell eigenspace.

When D_a is empty, U_-=v on all of R^3 and its inner trace condition is vacuous. The shell is D_b, still nonempty and open. Restriction and unique continuation remain valid (indeed injectivity is immediate from entire continuation). The proof never needs a nonempty inner boundary. The formerly possible double-empty geometry is excluded only for C/D by the binding convention.

### thm:flat_nonresonant_realizations

Every undilated smooth bounded shell has discrete positive Dirichlet eigenvalues. Common spatial dilation by c multiplies each by c^(-2), so the stated forbidden positive scale factors are exact. Their countability leaves an allowed nonzero amplitude in every punctured sufficiently small neighborhood of zero. The estimates do not require choosing amplitudes continuously in n.

With t_n=2^(-n) and delta_n=t_n/8 the supports are disjoint and avoid zero. On each support t is comparable to t_n. Differentiation gives the stated factor delta_n^(-q), and the amplitude bound tends to zero faster than every required t_n power for every fixed q. Extension by zero across zero is therefore smooth and flat. Positivity of c follows by choosing all amplitudes uniformly small. Radial dilation preserves nesting and connected exteriors and changes no jets; the incident is unchanged.

The exact required direct-problem dependency here is smooth dependence for a finite two-parameter family of graph maps (t,c), jointly with the incident boundary trace. Once that is available, the difference between the far-field maps at c(t) and at 1 factors as c(t)-1 times the integrated c derivative. It is consequently flat, including parameter and observation derivatives. This is a legitimate consequence of the cited analytic direct-solution theorem and fixed-sphere far-field representation; it is not inferred from far-field flatness alone. At each t_n the shell is nonresonant, so the just-checked incidence-kernel lemma forbids any nonzero entire exact equal-data incidence. The argument does not require the eigenvalues lambda_j(t) to be differentiably labeled.

### 4. Rotation and scaling

For y=k Q^T x the Laplacian gains k^2, so the normalized Helmholtz equation transforms to frequency k. The normalized plane transforms to exp(ik d dot x) with coefficient one. Since |y|=k|x|, the far field gains factor 1/k and observation argument Q^T xhat. Both obstacle fields use the same fixed factor. This is a normalization statement for existing auxiliary constructions only.

## CAUCHY_REALIZATION_BOUNDARY.md, in textual order

### Definitions and thm:cauchy_realization_criterion

The exterior map T_b uses the same normal pointing out of D_b for both physical traces. The scattered Dirichlet datum is -v; hence the physical normal derivative is exactly partial_nu v-T_b(v)=C_b v. Necessity of q=C_b v follows with no far-field normalization ambiguity.

Conversely W and U_b have equal value zero and equal derivative q in the same geometric normal direction. On gluing, the integration-domain normals on the two sides are opposite, so those interface terms cancel. The resulting distributional Helmholtz solution is smooth by interior elliptic regularity. It has zero inner Dirichlet trace and differs from v by an outgoing field at infinity, identifying it with the inner physical field. Its exterior scattered field equals the outer one. These steps need smooth Cauchy traces, supplied by the assumptions.

For D_a empty, the gluing is across Gamma into the whole D_b, so it produces a global Helmholtz field. The difference from v is then an entire outgoing field and vanishes by the whole-ball flux/Rellich argument. This is exactly the empty-obstacle direct solution, so the iff remains true. No inner boundary is required.

Injectivity uses a nonempty boundary patch of D_b, supplied by boundedness, smoothness, openness and the binding nonemptiness. Zero Dirichlet and Neumann data allow extension by zero across that patch as a distributional solution; unique continuation kills the exterior total field. Connectedness of the outer exterior propagates this conclusion throughout it. Entire outgoing uniqueness then kills v. This works equally for a disconnected obstacle with connected exterior whenever the other geometric assumptions hold. Restrictions to the distribution-Herglotz class or to the specified singleton plane preserve the equivalence; for the singleton the range test is precisely q=C_b p_d. If W is nonzero, the zero incidence cannot realize it because the zero-data outgoing direct problem has only the zero solution, followed by Cauchy uniqueness into the connected shell.

### lem:spherical_cauchy_range

For each mode the exterior spherical DtN multiplier is h_l'(R)/h_l(R). The Wronskian gives

    j_l'(R)-j_l(R)h_l'(R)/h_l(R) = -i/[R^2 h_l(R)].

Therefore the forced coefficient c_lm=i R^2 h_l(R)q_lm has the correct sign. h_l cannot vanish on the positive real axis since real j_l,y_l have a nonzero Wronskian.

For a global smooth Helmholtz field regular at the origin, its coefficients are c_lm j_l(r). The fixed-radius lower asymptotic j_l(M) comparable to M^l/E_l gives supergeometric decay of c_lm/E_l by taking arbitrarily large M and using the L^2 angular projection bound uniformly in m. Conversely this normalized supergeometric decay absorbs the geometric complex-solid-harmonic bound and the multiplicity 2l+1, giving normal convergence on every complex compact and of every derivative. Thus it is a genuine iff, not a real-analytic local sufficiency assertion.

The fixed-radius asymptotic |h_l(R)|=(1+o(1))D_l R^(-l-1) and E_l=(2l+1)D_l yield exactly

    |c_lm|/E_l=(1+o(1)) R^(1-l)|q_lm|/(2l+1).

Geometric multiplication and polynomial factors preserve the quantified condition for every A>0. Finitely many modes do not matter. This proves the q supergeometric iff.

In a real orthonormal harmonic basis, the plus-sign complex-linear pairing gives regular coefficients 4 pi i^l mu_lm. Distribution coefficients are polynomially bounded, and any polynomially bounded array defines a distribution by the rapid decay of smooth test coefficients (including the multiplicity). Hence distribution-Herglotz realization is exactly polynomial boundedness of c_lm, equivalently of h_l(R)q_lm. The argument does not accidentally replace distribution densities by measures or smooth densities.

### lem:local_analytic_cauchy_data_are_insufficient

For one normalized zonal harmonic per degree, q_l=eta^l gives exponential angular coefficient decay and a real-analytic sphere function. In the displayed local field the bracket vanishes at R, and differentiating it there gives the Wronskian +1/R^2, so the prefactor R^2 gives normal derivative exactly q.

The two high-degree product terms have geometric factors eta^l(R/r)^l and eta^l(r/R)^l, with only fixed polynomial factors and bounded radial prefactors after cancellation of D_l/E_l. They and every fixed derivative converge on compact subannuli eta R<r<R/eta. The smooth limit is an actual Helmholtz solution; interior analytic regularity makes it an analytic germ. Its q sequence is not supergeometric, so no entire realization exists.

For q_l=(2R)^l/D_l, the double-factorial growth makes q supergeometric. The product h_l(R)q_l has modulus (1+o(1))2^l/R, not polynomial growth. Thus it has an entire realization and lacks a distribution-Herglotz realization. These examples impose no second zero boundary, as the manuscript explicitly records.

## Empty-obstacle supplement

For the fixed coefficient-one plane exp(ik d dot x), the empty obstacle has zero scattered field. Equality of its full far field with that of D gives zero scattered field outside a containing ball by Rellich; connected exterior unique continuation gives zero throughout the exterior. If D is nonempty bounded open, its boundary is nonempty. Smooth boundary regularity allows the sound-soft trace, which would require the nowhere-zero plane wave to vanish. Its real-space modulus is exactly 1, a contradiction. Hence D is empty. This argument does not impose nonemptiness on the original admissible class and does not extend to an arbitrary entire incidence with real zeros.

## Findings and dependency status

No local critical error or genuine reasoning gap was found in the audited spectral-repair, incidence-kernel, dilation, Cauchy-realization, spherical-range or empty-obstacle arguments under the binding hypotheses. All asserted local deductions above were reconstructed directly.

The root still must combine this bounded review with its independent checks of (a) the all-degree base resonance classification, (b) the complete canonical seed and Borel application, and (c) primary-source applicability for the direct exterior solution theorem. This file is not a replacement for those checks.

The explicitly unproved route condition is realization of the particular repaired shell field in the required global incidence class, equivalently its particular q belonging to the required range of C_b (and q=C_b p_d when the specified plane is required). Since the submitted theorem does not claim that implication, it is a scope boundary rather than a defect of B–D. No original nonempty fixed-plane uniqueness conclusion is established here.

Reproduction: check the displayed identities in the submitted SPECTRAL_REPAIR_ATTACK.md and CAUCHY_REALIZATION_BOUNDARY.md in their written order, with the opening convention applied before either proof. This sub-audit used no numerical computation or runtime modification.
