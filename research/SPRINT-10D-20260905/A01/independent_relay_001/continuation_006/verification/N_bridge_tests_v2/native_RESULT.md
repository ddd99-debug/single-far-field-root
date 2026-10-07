# Independent proof verification

Terminal verdict: PROVED

Run: 20260908T185030Z_c29bcf918378. RH_MODE = AUDIT_RH.

This is a scoped verification result; it makes no canonical project-state edit.

## Theorem and hypotheses

The input theorem is the supplied complete scoped physical current bridge tests (A), (B), and (C). Its hypotheses and exact quantified conclusions are the user-supplied statement; the operational metadata records the following normalized description.

"Complete scoped physical current bridge tests. Original physical class: fixed k>0, real unit d, bounded one-sided C-infinity open D in R^3 with connected exterior G_D, actual U=exp(ik x dot d)+u^s, outgoing u^s, Helmholtz equation, and zero Dirichlet data on the entire boundary.\n(A) For any bounded connected component Omega of {U!=0}, rho=|U|, q=U/rho, beta=Im(dU/U), A=rho^2|beta|^2, E=integral A satisfy 0<E<infinity. The integer period subgroup is nonzero m Z, m>=1. There exists smooth q0:Omega->S1 with q0^m=q and Im(dq0/q0)=beta/m. For A0=A/m^2, E0=E/m^2 and any smooth real 2pi-periodic g, integral A0 g(q0)=E0/(2pi) integral_0^(2pi)g. For any smooth real periodic f, rho f(q0) is in H_0^1(Omega) and Q[rho f(q0)]=E0/(2pi) integral(f'^2-m^2 f^2). The trial map is injective, its negative index is 2m-1, radical dimension 2 and maximal nonpositive dimension 2m+1. Unrooted q gives E/(2pi) integral(f'^2-f^2), indices 1,2,3.\n(B) b(t)=0 for t<=0 and exp(-1/t) for t>0; eta(s)=b(4-s)/(b(4-s)+b(s-1)); r=sqrt(x1^2+x2^2), B(r)=sqrt(16-r^2); D_cup={r<4,-B(r)<z<B(r)-6 eta(r^2)} is admissible with connected exterior. For every k>0 its actual incident exp(ikz) field has both strict signs of j dot e3 in the fluid part of every slab {r<2,alpha<z<beta},0<alpha<beta<1. Rotation R e3=d transfers this to exp(ik x dot d). Cup independent of k, disproving universal j dot d>=0.\n(C) For every fixed nonempty admissible D there is kappa_*(D)>0 such that all 0<kappa<kappa_* and all real unit d have actual total fields nowhere zero in the entire exterior and a smooth global real phase, uniformly in d with geometry-dependent constants. For each originally prescribed k,d, some a R_d D_cup with a=kappa/k has no exterior zeros, a smooth global phase and zero loop periods, and both signs of j dot d in every scaled rotated mouth slab. Its nonzero set is the connected unbounded exterior, with no bounded component.\n(A) is conditional, not existence of a bounded nonzero component. (B),(C) are single physical obstacles and intermediate countertests, not equal-data distinct pairs or inverse uniqueness. No numerical or finite-mode premise."

## Verdict and proof scope

The full supplied markdown proof was checked sequentially, including its auxiliary structural lemmas. No critical errors or gaps were found. For (A), the modulus cutoffs justify H_0^1 approximation and all integration-by-parts limits without assuming regular nodal boundaries. The lift-rigidity argument, nonzero period subgroup, phase-root construction, uniform phase-energy pushforward, exact quadratic form and Fourier index counts are valid. For (B), the explicit cup is smooth and admissible with connected exterior; its material side and bottom force zero aperture flux, and analyticity plus the positive far-field current force both strict signs in every stated fluid slab. For (C), the variational Newton-layer inverse is correctly identified with the actual potential. The kernel estimates establish the stated Sobolev operator perturbation and trace consistency, yielding a physical scattered-field bound uniform in small frequency and incident direction. The negative-part argument proves inner positivity, the far bound excludes remaining zeros, and the two phase formulas agree exactly on their overlap. Scaling and rotation preserve coefficient-one incidence, outgoingness and both current signs at the originally prescribed k,d. All three scoped assertions therefore follow. This acceptance neither asserts existence of a bounded nonzero component nor proves unrestricted inverse uniqueness or an exact distinct same-data obstacle pair.

Critical errors: 0. Gaps: 0. First unproved or false line within the supplied scoped theorem: none found.

The original-goal arrow remains: physical plane-wave and whole-boundary constraints -> exclusion of an ambiguity-producing bounded nonzero component with nonzero phase period.

## Dependencies and sequential verification

The following records preserve the mathematical reading order. Helper agreement is corroboration; the recorded deductions supply the evidence. No numerical computation, formal proof, prior author verdict or model consensus is a premise.

### 1. Input hypotheses and scope

- k>0 and real unit d; incident coefficient exactly one.
- D bounded, one-sided C-infinity open in R^3; exterior G_D=R^3\closure(D) connected.
- Actual smooth exterior outgoing Dirichlet total field U; Helmholtz equation and zero entire-boundary trace.
- A: Omega is a bounded connected component of {U!=0}; existence is not asserted.
- C: fixed nonempty D; small kappa threshold may depend on D but must be uniform over unit d.

Only assertions A/B/C and explicitly included auxiliary claims; no inverse-uniqueness or equal-data pair promotion.

### 2. Scope, dependencies, and conventions

- Smooth up-to-boundary regularity and outgoing O(r^-1) field/gradient estimates are stated explicitly for the actual physical solution.
- The harmonic lift e^(ks)U has four-dimensional Laplacian e^(ks)(Delta U+k^2 U)=0, yielding interior analyticity.
- Historical preparation/verifier labels and local inspiration references are not accepted as mathematical evidence.

### 3. lem:physical-preliminaries

- A real linear dependence on any open set analytically extends through connected G_D. Along rd at phases 2pi n and 2pi n+pi/2, the outgoing O(1/r) correction forces both coefficients to vanish.
- For sufficiently large R, |U|>1/2 outside B_R; its connected exterior is in one nonzero component, and every unbounded component meets it.
- A boundary point of a bounded nonzero component inside G_D must have U=0 by a small connected nonzero ball argument; remaining boundary points lie on partial D and have zero trace.
- Compactness plus finitely many smooth boundary charts bounds U and its exterior gradient on the relevant compact region. Thus component energy is finite and U extends continuously as zero on its entire boundary.
- j=v grad w-w grad v has divergence zero and j=kd+O(1/r), giving analytic j dot d and positive limit k.

### 4. lem:modulus-cutoff

- rho is smooth and positive in Omega; grad rho=(v grad v+w grad w)/rho gives |grad rho|<=|grad U|.
- The closed support of chi(rho/epsilon) lies in compact closure(Omega) intersect {rho>=epsilon}, which cannot meet its zero boundary and is therefore compactly contained in Omega.
- The shrinking shell indicators tend pointwise to zero in Omega; integrable |grad U|^2 supplies dominated convergence.
- A smooth multiplier on Omega has bounded derivatives on the compact cutoff support, irrespective of its behavior near the boundary.

### 5. lem:lift-rigidity-without-bounded-lift

- A continuous phase lift is smooth by comparison with local arguments; beta=dtheta and j=rho^2 grad theta.
- f(theta)=arctan(theta) is a legitimate bounded smooth multiplier; its positive derivative produces the stated nonnegative bulk term.
- On epsilon<rho<2epsilon, |j| |grad chi|<=2C |grad U|^2, so the error vanishes without a bounded phase assumption.
- Fatou forces rho^2|grad theta|^2/(1+theta^2)=0 everywhere; connectivity gives constant phase, contradicted by the physical real-linear independence.

### 6. lem:period-detection

- Local phase arguments give beta=da, d beta=0 and integral beta=2pi n on any closed piecewise smooth curve.
- If every loop integral is zero, path integration from a base point is independent of path, smooth locally, and exponentiates to q; the preceding rigidity lemma excludes it.
- Homotopy invariance follows from local exactness and subdivision; hence a nonzero period rules out simple connectivity.

### 7. lem:current-extension-and-reversal

- |j|<=rho|grad U| tends to zero on the component boundary, so the zero extension is continuous and compactly supported.
- Testing div j with phi chi and the same shell bound proves integral j dot grad phi=0 for every smooth phi (only compact-region bounds are needed). Linear coordinate choices give integral j=0.
- If j dot d vanished on the component, connected-exterior analyticity would contradict its far limit. Either one-sign assumption would then contradict its zero integral, giving both strict signs.
- The plane flux is continuous and compactly supported. Testing phi=eta(x dot d) shows its distributional derivative is zero, so every plane flux is zero.
- For the slice exception set, each countable interior box admits a fixed transverse coordinate where analytic h(t) is not identically zero. Its zeros are discrete, and the union of these countable sets covers all exceptional slices.
- On every remaining nonempty slice, continuity, nontriviality and zero integral force both signs.

### 8. lem:exterior-matching-and-component-exclusion

- Zero far field of the outgoing difference annihilates each outgoing spherical-Hankel coefficient; spherical harmonic completeness gives equality outside a common ball, then analyticity gives equality on the unbounded common-exterior component E.
- A point of partial E inside G_D must lie on partial H: a small connected common-exterior ball would otherwise place it in E, while an interior H point cannot be a limit of E.
- Matching plus the entire zero trace on partial H imply U_D=0 on partial E intersect G_D. Paths in a nonzero component cannot cross this boundary.
- The unbounded nonzero component meets the far exterior and lies in E. Every excluded component is bounded.
- One-sided smoothness gives D=int closure(D), so H not subset D supplies a nonempty open H\closure(D); analyticity ensures a nonzero point there and hence an excluded bounded component.

### 9. lem:nested-increments-and-maximality

- For D subset H, the connected G_H is exactly the unbounded common-exterior component.
- Every boundary point of a component of H\closure(D) lies on the appropriate material boundary, where matching or the original trace makes U_D zero.
- A nonzero point exists in each nonempty increment by analyticity, and its nonzero component cannot leave across that zero boundary.
- Zero periods on every bounded nonzero component, together with period-detection, mean there are no such components; this forces each same-data H subset D. Applying the property to both fields gives equality.
- This is explicitly a conditional maximality assertion, not general uniqueness.

### 10. thm:physical-ambiguity-circulation and dependency-block scope

- The preceding lemmas prove the auxiliary period/current/exclusion/maximality content used later. References to conclusions 1-4 of the historical statement.md are organizational labels; no unstated additional conclusion is used to establish A/B/C.
- The first original-goal implication is explicitly left open and is not promoted into the scoped theorem.

### 11. New exact phase trial form derivation: admissibility and (P1)

- Finiteness follows from A=rho^2|beta|^2<=|grad U|^2. Vanishing E would imply beta=0, hence constant q on connected Omega, contradicting real-linear independence.
- For z=rho f(q), or later z=rho f(q0), |z|<=C rho and |grad z|<=C|grad U|. With z_epsilon=z chi(rho/epsilon), the terms (1-chi)z and (1-chi)grad z tend to zero in L2 by dominated convergence. The remaining gradient term obeys |z grad chi|<=C|grad U| 1_{epsilon<rho<2epsilon}, hence tends to zero in L2. Thus z is in H_0^1 on the possibly irregular component.
- Testing divergence of j with f(q)chi gives integral A f'(q)=0; the boundary error is bounded by the already established shrinking shell energy.
- Every smooth zero-mean periodic g has a smooth periodic primitive, so integral A g(q)=E/(2pi) integral g. Positivity of E is independently proved; no arbitrary measure assumption is made.
- Surjectivity of q is also ensured by any nonzero-degree period loop, so the assertion about its entire circle image does not depend on merely dense measure support.

### 12. New exact phase trial form derivation: amplitude equation and (P2)

- Locally U=rho e^(i theta), and the real Helmholtz equation gives -Delta rho=(k^2-|beta|^2)rho with the stated sign.
- Multiplication by rho f(q)^2 chi and compact integration by parts produces f^2|grad rho|^2+2rho f f' grad rho dot beta+(|beta|^2-k^2)rho^2 f^2.
- The additional cutoff term is bounded by C integral_shell |grad U|^2, and every main term by an integrable multiple of |grad U|^2+rho^2.
- Expanding |grad(rho f(q))|^2 cancels the amplitude and cross terms through that identity, leaving integral A(f'^2-f^2). Applying P1 gives P2, and real polarization gives all mixed terms.

### 13. New exact phase trial form derivation: period subgroup, root, and (P3)

- All periods are integer multiples of 2pi. To combine loops at different base points, conjugate each by a connecting path; the connector integrals cancel. Concatenation and reversal then make the set a subgroup of Z, and period-detection makes it mZ for m>=1.
- Choose a base mth root of q(x0). Define q0(x) by that root times exp((i/m) integral_path beta). Two paths differ by 2pi m n, so q0 is single valued. Local exactness proves smoothness, q0^m=q, and beta0=beta/m.
- In the rooted test, j=m rho^2 beta0 and grad f(q0)=f' beta0, giving m integral A0 f'=0 and hence the asserted uniform A0 pushforward with E0=E/m^2.
- The amplitude equation retains |beta|^2=m^2|beta0|^2, while the trial derivative uses beta0. Cancellation therefore yields exactly E0/(2pi) integral(f'^2-m^2f^2).
- Applying the positive pushforward to f^2 proves injectivity, including when trial functions are interpreted as H1 equivalence classes (their smooth representatives are zero if zero almost everywhere).
- The Fourier constant and degrees 1,...,m-1 are negative, degree m is null, and higher degrees are positive. The supplemental detailed lemma below supplies the maximality arguments.

### 14. lem:zero_extended_physical_current

- The current divergence cancels by the common real Helmholtz equations.
- U=0 on the whole smooth material boundary and bounded exterior derivatives make j=0 there; its zero extension is continuous.
- Compactly supported exterior integration by parts has zero material-boundary flux, giving distributional divergence zero. Compact smooth boundaries admit the required finite local covering.
- Analyticity and the expansion U=p+O(1/r), grad U=ik d p+O(1/r) give j dot d=k+O(1/r).

### 15. lem:explicit_admissible_cup

- The denominator of eta never vanishes: simultaneous vanishing would require s>=4 and s<=1. The cutoff is smooth, takes values in [0,1], and is exactly one on s<=1 and zero on s>=4.
- For r<=2, the upper/lower gap is at least 2sqrt(12)-6>0. For r>=2 the object is the unchanged ball; the smooth flat cutoff joins at r=2, and the equatorial graph singularity at r=4 is only a sphere-chart issue.
- Dependence on r^2 makes the upper graph smooth on the axis; the separated lower boundary and unchanged spherical part give a one-sided embedded C-infinity boundary.
- Any fluid point inside the sphere is above the upper graph; its vertical upward ray stays fluid and reaches outside the ball, proving connected exterior.
- At r=2 and -3<=z<=1, both strict material inequalities hold. At z=-3, r<=2, -B<=-sqrt(12)<-3 and h>=sqrt(12)-6>-3. These compact side and bottom sets lie inside D.
- For r<1, h=B-6<=-2, so the nonempty cylinder r<1,0<z<1 lies in the fluid.

### 16. lem:zero_aperture_flux

- The zero-extended current is continuous and distributionally divergence free throughout R3.
- Mollification makes the field smooth and divergence free; the divergence theorem applies to each finite cylinder. Uniform convergence on its compact boundary allows passage to the original flux.
- The closed cylinder side and bottom lie in material and contribute zero; hence the disk flux is zero for every -3<t<1, without requiring a transverse top/material intersection.
- The phrase 'field is nonzero in an open central part' can only assert a nonempty open nonzero subset at this stage; that follows because U cannot vanish on the whole open fluid cylinder. B does not assert zero-freeness of this entire cylinder at arbitrary k.

### 17. thm:physical_cup_backflow_at_every_frequency

- A one-sign assumption in a fluid mouth slab extends to the same weak sign on each whole disk because J=0 in material.
- The disk integral is zero for every height; continuity forces J_z=0 throughout each disk, hence j_z=0 on the nonempty central fluid open cylinder.
- Analyticity on connected G_D then gives j_z identically zero, contradicting its limit k>0. Both the nonnegative and the nonpositive assumptions are excluded, giving both strict signs in every specified slab.
- For R in SO(3), U_d(x)=U(R^-1 x) solves the prescribed rotated boundary/radiation problem, retains coefficient one, and uniqueness identifies the actual field. The current transforms by R, preserving its dot product with the rotated direction.
- The cup geometry is independent of frequency and no bounded nonzero component or equal-data pair is claimed.

### 18. lem:phase_form_index_details

- Under the injective trial map the real Fourier basis diagonalizes the polarized form, with one constant coefficient -m^2 and cosine/sine coefficients n^2-m^2.
- The negative subspace has 1+2(m-1)=2m-1 dimensions and the degree-m radical has exactly two.
- A negative subspace of larger dimension would have a nonzero vector whose projection to degrees <m vanishes; its quadratic form would be nonnegative, a contradiction.
- A nonpositive subspace larger than 2m+1 would have a nonzero vector whose projection to degrees <=m vanishes; its form would be strictly positive.
- Testing a radical vector against each Fourier mode eliminates all coefficients except degree m; smooth Fourier convergence in H1 justifies the identities beyond polynomials.
- For the unrooted phase, the computed form has m=1, giving dimensions 1,2,3.

### 19. thm:complete_current_bridge_tests (A/B assembly)

- The displayed A and B statements match the respective supplied target parts, including all quantifiers, root normalization, index counts, whole-boundary sound-soft condition, rotation and frequency independence.
- Every mathematical carrying dependency has been checked above; preparation-history text is not used as evidence.
- The preceding two-part theorem is an intermediate assembly, followed later by C and the complete three-part theorem, not a substitution for the user target.

### 20. Small physical obstacles: dependency boundary

- The static inverse, low-frequency operator estimate and physical far bound are claimed as proved here, not imported from a survey or a prior verdict.
- The foundational inputs are standard Sobolev/trace, Hilbert-space coercivity, Schur, distributional potential, harmonic regularity and minimum principles. Their needed hypotheses are supplied locally; their applications are checked below.
- Fixed smooth compact Gamma permits finite charts, uniform kernel integrability constants, and surface Sobolev spaces. No connectedness of D itself or simple connectivity of G is introduced.

### 21. lem:static_energy_inverse

- Hdot^1 is the completion under the gradient norm; the 3D Sobolev inequality embeds it in L6. On bounded neighborhoods, Holder bounds local L2, so the H1 trace is bounded by the homogeneous norm.
- The flat extension multiplier exp(-|t|sqrt(1+|xi|^2)) has squared H1 norm controlled by integral sqrt(1+|xi|^2)|fhat|^2; charts and cutoffs give a bounded compactly supported right inverse on compact Gamma.
- For sigma in H^-1/2, its trace functional is bounded on Hdot^1. Lax-Milgram supplies W_sigma and its upper energy estimate.
- Using v=Ef in the variational identity and taking the dual norm gives ||sigma||<=C_E||grad W_sigma||. This proves the lower energy estimate rather than assuming layer coercivity.
- The identity for W_sigma and W_tau gives the bounded Hermitian form a(sigma,tau)=integral grad W_sigma dot conjugate(grad W_tau). Its diagonal bounds ||sigma||^2 below; Lax-Milgram on H^-1/2 proves the trace operator is onto H^1/2 and injective.
- For smooth sigma, the Newton layer is uniformly bounded locally because r^-1 is integrable on a compact 2D surface; it decays O(r^-1), hence belongs to L6. Its distributional Laplacian is the same surface distribution as W_sigma.
- Their difference is an entire distributionally harmonic L6 function; Weyl regularity and the mean-value/Holder bound |h(x)|<=|B_R|^-1/6||h||6 force it to vanish.
- Smooth-density approximation converges in Hdot^1 and off-surface duality potentials converge with all fixed derivatives on separated compact sets. This identifies the actual Newton potential and its energy trace for all H^-1/2 densities; no layer-jump identity is presumed.

### 22. lem:uniform_low_frequency_perturbation

- The exact Taylor identity (e^(i kappa r)-1)/(4pi r)=i kappa/(4pi)-kappa^2 r/(4pi) integral_0^1(1-s)e^(i s kappa r)ds yields the stated remainder bounds.
- On a fixed bounded set, R=O(kappa^2 r), first Cartesian derivatives are O(kappa^2), and second derivatives are O(kappa^2/r). Tangential mixed derivatives have the same bound, including bounded chart/curvature terms.
- The surface integral of r^-1 is uniformly finite in both variables by smooth local graphs and compactness. Schur therefore bounds the kernel, its first derivatives and mixed derivatives in L2.
- Solving (I-Delta_Gamma)v=sigma by Lax-Milgram on H1 gives sigma=v+div_Gamma(-grad_Gamma v), with both L2 terms bounded by ||sigma||H^-1.
- Integration by parts in the density variable uses those L2 terms; applying Schur to the resulting kernel and its first output derivatives proves K_kappa:H^-1->H1 with norm O(kappa). The embeddings H^-1/2 into H^-1 and H1 into H^1/2 give exactly (L3).
- The weak mixed derivatives introduce no diagonal delta: first derivatives are bounded near a punctured surface diagonal, and the shrinking circle boundary integral tends to zero.
- For volume output, the same representation involves bounded zeroth-order kernels and gradients at worst C kappa^2/r. The two-space Schur bounds sup_x integral_Gamma r^-1 and sup_y integral_volume r^-1 are finite, giving H1_loc remainder potentials.
- For smooth densities the remainder potential is continuous across Gamma, with its surface integral as trace. Approximation in H^-1 and convergence of both H1_loc potentials and H1 surface operators identify the trace for all required densities.
- V_kappa=V0(I+V0^-1(V_kappa-V0)) has the correct domains; a perturbation norm less than 1/2 yields the claimed inverse and uniform bound by Neumann series.

### 23. lem:uniform_physical_far_bound

- The H1(Gamma) norm of exp(i kappa x dot d) is uniformly bounded for kappa<=1 and |d|=1, hence so is its H^1/2 trace norm.
- The uniform inverse gives sigma=-V_kappa^-1 p with bounded H^-1/2 norm independent of small kappa and d.
- The layer has trace -p, satisfies Helmholtz off Gamma, and lies in H1_loc. The outgoing-kernel expansion with tangential y derivatives can be paired with the fixed-order density and proves outgoingness for each kappa>0.
- Smooth-boundary elliptic regularity applies to this weak Helmholtz solution with smooth trace. Physical exterior uniqueness then identifies the constructed layer with the actual u^s.
- For |x|>=2R_D+1, |x-y|>=|x|/2. The kernel is O(1/|x|), and its first tangential y derivatives are bounded by (kappa/|x-y|+|x-y|^-2)/(4pi)=O(1/|x|), uniformly for kappa<=1.
- These pointwise estimates bound the surface H1 and therefore H^1/2 kernel norm by C/|x|. Duality gives (L6) with C_far depending only on fixed geometry and the fixed small-frequency interval.

### 24. lem:global_nonvanishing_and_phase

- Choose fixed R>2R_D+1 with C_far/R<1/4, L=R+1, and kappa_* no larger than min(kappa1,1/(4L)). All choices are independent of d.
- For |x|>=R, the scattered bound gives |U|>3/4. On |x|=L, cos(kappa x dot d)-|u^s|>=1-1/32-1/4=23/32>0.
- On B_L\closure(D), v=Re U is smooth with zero Gamma trace and positive outer trace; its negative part belongs to H_0^1. Testing yields integral |grad v_-|^2=kappa^2 integral v_-^2 with the correct sign.
- Zero extension to (-L,L)^3 and the stated one-dimensional estimate give ||v_-||2^2<=4L^2||grad v_-||2^2. Since 4kappa^2L^2<1, v_-=0.
- Now Delta v=-kappa^2 v<=0. An interior zero of nonnegative v implies a zero open set by the strong minimum principle, then connected-exterior analyticity contradicts the positive outer-sphere values. This avoids needing an unstated connectivity property of the truncated domain.
- Thus v>0 in the inner region and the far modulus bound covers all remaining exterior points, proving absence of zeros (the material boundary itself is not part of G).
- The inner phase is the right-half-plane argument; the outer phase is kappa x dot d+Arg(1+e^(-i kappa x dot d)u^s). Both are smooth and exponentiate to q.
- On the overlap R<|x|<L, |theta_out|<1/4+arctan(1/3)<7/12<pi/2, so it equals theta_in exactly rather than just modulo 2pi. They patch to a global smooth real phase without simple connectivity.

### 25. thm:fixed_plane_backflow_without_zeros_or_phase_periods

- The all-frequency cup theorem is already proved and applies at any chosen 0<kappa<kappa_*(D_cup).
- For a=kappa/k>0 and R_d e3=d, the composition U_kappa,e3(R_d^-1 x/a) has incident term exactly exp(ik x dot d), not a changed amplitude or direction.
- The Laplacian scales by a^-2, the zero boundary trace transfers to a R_d D, and the outgoing factor transforms e^(i kappa r_y)/r_y into a e^(ik r_x)/r_x. Uniqueness identifies the actual prescribed physical field.
- Smoothness, one-sided geometry and connected exterior are preserved by the positive scaling and rotation.
- The transformed current is a^-1 R_d j(R_d^-1 x/a), so both strict incident-direction signs persist in every correspondingly scaled rotated slab.
- Nonvanishing and the smooth real phase transfer by composition. The connected exterior is unbounded for a bounded obstacle, so it is the entire nonzero set and has no bounded nonzero component; exact phase differentials give zero loop periods.
- The small-frequency parameter is auxiliary and the final field is at exactly the originally fixed k,d. The construction is one obstacle and makes no equal-data pair or global uniqueness assertion.

### 26. thm:complete_physical_current_bridge_tests_ABC and hypothesis-use audit

- The final three-part statement matches the user target and combines the checked A/B and C dependencies.
- Boundedness gives compact boundaries and far-field regions; one-sided C-infinity geometry gives traces/regularity and cup admissibility; connected exterior enables analytic continuation, physical uniqueness and the final one-component conclusion.
- k>0 and coefficient-one incidence give real-linear independence and the strictly positive far current used in A/B. Unit real d gives incident modulus one, uniform boundary estimates and exact rotation covariance.
- The bounded-component hypothesis is essential only in A's compact cutoff/conservation argument. C holds for each fixed nonempty geometry uniformly in d, not uniformly over all obstacles.
- No numerical approximation, phase-zero equivalence, finite-mode surrogate, author verdict, hidden axiom or unrestricted uniqueness inference is used.
- No first unsupported implication was found within the scoped A/B/C theorem. The separately named original-goal arrow remains expressly unproved and outside this verdict.

## Reference applicability

### Whole supplied packet: citation inventory

No external research-paper theorem is used as a carrying premise. Local historical circulation/cup blocks are included in full and verified directly.

The complex_envelopes_full_proof.md path is described as inspiration for mechanisms now reproved. The Colton MSRI survey is expressly not used to establish the low-frequency estimate. Native verification labels, previous results and numerical scouts are excluded.

### Foundational tools throughout the proof

3D homogeneous Sobolev inequality; smooth compact-surface H1 trace with bounded right inverse; Lax-Milgram for bounded coercive sesquilinear forms; Schur kernel bounds; density in surface Sobolev spaces; Newton distributional fundamental solution; Weyl lemma and harmonic mean value; strong minimum principle for nonnegative superharmonic functions; smooth elliptic boundary regularity and exterior Dirichlet uniqueness.

The input distinguishes its smooth 3D scalar Helmholtz/Newton setting from 2D logarithmic kernels, elasticity, and unproved low-frequency operator estimates. Root statement records verify exact local applications, including compactly supported trace extension, the correct H^-1/2 and H^1/2 dual spaces, both Schur integrals, and use of the minimum principle only after v>=0 has been proved.

### lem:static_energy_inverse — optional independent literature cross-check

In three dimensions, for a compact smooth boundary Gamma of a bounded domain, the Laplace Newton single-layer boundary operator V_0 with kernel 1/(4 pi |x-y|) is a bounded coercive isomorphism from H^{-1/2}(Gamma) to H^{1/2}(Gamma).

Returned arXiv 1902.02264 Lemma 3.5/Corollary 3.6 concern the vector-valued isotropic-elasticity single-layer operator with Lamé parameters; they are not the scalar Newton operator and were rejected as matches. The result from arXiv 1803.07550 concerns very weak Dirichlet solution regularity and also does not match.

Phan and Steinbach, Boundary integral equations for optimal control problems with partial Dirichlet control, TU Graz report 2014/2, Section 2 and Section 3, use a bounded Lipschitz domain in R^n, n=2 or 3, and explicitly state scalar Laplace V:H^-1/2->H^1/2 ellipticity and invertibility; a diameter restriction is imposed only for n=2. This corroborates the ordinary scalar 3D statement. The submitted variational proof itself covers all of its allowed compact smooth boundaries.

Le Louër's equation (29) has the same scalar Laplace kernel applied componentwise, and Theorem 10(ii) confirms the 3D inverse, but its paper-level setup assumes a simply connected surface. It is not imported for the target's arbitrary exterior topology. Failure of the initial theorem search to match is not evidence of a false mathematical claim.

[Phan and Steinbach, Boundary integral equations for optimal control problems with partial Dirichlet control (2014), Sections 2–3](https://www.applied.math.tugraz.at/berichte/Bericht0214.pdf).

[Le Louër, Boundary integral equation methods for Lipschitz domains in linear elasticity (2024), Section 3.1, Theorem 10(ii)](https://www.numdam.org/item/10.5802/crmath.317.pdf).

## Reproducibility and limitations

Read the supplied statement/proof in its written order and replay the detailed deductions above. Inspect raw_logs/statement_checks.jsonl and raw_logs/reference_checks.jsonl for the complete timestamped audit. The exact arXiv theorem-search response is retained in arxiv_search_response.json; unmatched elasticity results were not used as scalar Newton evidence.

No mathematical numerical claims were made. package_audit.py only packages recorded evidence and verifies artifact integrity; it cannot decide proof correctness. It uses Python's installed standard library and performs no network access or installation.

To regenerate the report and checksums from the persisted current-run memory, execute the installed interpreter C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe with this directory's package_audit.py.

The independent mathematical audit used gpt-6-astra with ultra reasoning for both bounded helper roles. All new artifacts stay in this isolated verification workspace. No Git branch, frozen source, other workspace, canonical control file, or Goal status was modified.

The verification file was validated and written by the native verifier tools before this artifact package was assembled.
