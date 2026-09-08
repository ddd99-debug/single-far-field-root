# Independent verification: auxiliary C3 Dirichlet cell

Terminal verdict: PROVED

Native JSON verdict: correct

Run: 20260908T201909Z_a46c7ae89167

RH_MODE: AUDIT_RH

All mathematical roles inherited the required gpt-6-astra / ultra policy. Allowed visibility was the supplied full statement, proof and source appendix, current verifier instructions, and independent primary-source retrieval. No previous verdict was used. This result is an analytic audit of the supplied auxiliary theorem; it does not change canonical state or the original Goal.

## Theorem and hypotheses

For every fixed k>0 and unit d in R3, all sufficiently small positive members of the explicitly defined C3 radial deformation, followed by a positive similarity, have the six listed interior Dirichlet properties. The quantifier is one positive interval in epsilon, not a selected sequence. No exterior incident/outgoing hypothesis was assumed.

## Sequential proof checks

### Statement: hypotheses, quantifiers and verification scope

- Input is complete usable mathematical markdown, sections 1–11 plus a source appendix.
- Target is for every fixed k>0 and unit vector d, existence of one epsilon_0>0 and constructions for every 0<epsilon<epsilon_0.
- Only auxiliary interior Dirichlet assertions 1–6 are claimed. Exterior plane-plus-outgoing matching and the original Goal are expressly excluded.
- k>0 is needed for positive spatial scaling and unit d for the chosen rotation; no original scattering hypotheses are silently replaced.

### Section 1: functional analysis, ground states, Hopf and regularity inputs

- On a bounded smooth domain, the shifted Dirichlet energy form is coercive, its solution operator maps L2 boundedly into H_0^1, and compact embedding makes its L2 resolvent compact and self-adjoint. The compact spectral theorem supplies min-max with multiplicity.
- For real bounded smooth potentials, use a sufficiently large shift for coercivity. Absolute value preserves the real Rayleigh quotient. A nonnegative minimizing weak eigenfunction is smooth and strictly positive by the strong minimum principle. Every real ground eigenfunction consequently has one sign; an independent orthogonal combination would change sign, proving simplicity.
- For (-Delta+V)v=lambda v, the stated M>=max(0,sup(V-lambda)) gives (Delta-M)v=(V-lambda-M)v<=0 and zero-order coefficient -M<=0, exactly the sign needed for the strong minimum and Hopf lemmas.
- For the annular barrier b=exp(-A rho^2)-exp(-A a^2), (Delta-M)b=(4 A^2 rho^2-2nA-M)exp(-A rho^2)+M exp(-A a^2)>0 on a fixed annulus a/2<=rho<=a for A sufficiently large. Compare v-delta b on its two boundaries, then obtain strictly negative outward derivative at tangency.
- The displayed fixed-domain estimate is the standard global Dirichlet H^{s+2} estimate for smooth boundary; source identity/applicability is reserved for the subsequent reference-check stage. It is used on the fixed torus, not as an unsupported varying-boundary estimate.
- For positive Dirichlet lambda, Delta_{x,s}(exp(s sqrt(lambda))W)=0. Harmonic interior analyticity implies analyticity of W at s=0, without assuming boundary continuation.

### Section 2: disk gap, angular reduction and fully isolated double eigenvalue

- Connected disk ground-state simplicity gives gamma=mu_2-mu_1>0. R=1+max(3,2/sqrt(gamma)) implies R>=4 and (R-1)^(-2)<=gamma/4.
- Exact angular Fourier decomposition is valid for the rotational product domain and weighted measure r dr dz dphi. The map q->sqrt(r)q is unitary on the transverse weighted space.
- Differentiating q=r^(-1/2)v gives -q_rr-r^(-1)q_r=r^(-1/2)(-v_rr-(1/4)r^(-2)v), hence H_m=-Delta_{r,z}+(m^2-1/4)r^(-2), including the negative sign of the m=0 potential.
- H_1-H_0=r^(-2)>=(R+1)^(-2); H_m-H_1=(m^2-1)r^(-2)>=(m^2-1)/(R+1)^2 for |m|>=2. These form comparisons yield (2.2) and (2.3).
- The translated disk has eigenvalues mu_n. H_0>=-Delta-1/[4(R-1)^2] gives (2.4), while H_1<=-Delta+3/[4(R-1)^2] gives (2.5). Their difference is >=gamma-(R-1)^(-2)>=3gamma/4.
- For every integer m and n>=2, H_m>=H_0 implies lambda_{m,n}>=lambda_{0,n}>=lambda_{0,2}. The sole level below lambda_* is the simple m=0 ground state, and the only modes at lambda_* are simple m=+1 and m=-1 grounds. All other modes lie above by the stated positive bounds. Real multiplicity is exactly two and positions are 2 and 3.
- Multiplying the positive H_1 ground state by r^(-1/2)>0 preserves positivity and multiplies its zero-boundary normal derivative by that positive factor. Hopf plus compactness/Taylor expansion gives the uniform distance lower bound; compact interior positivity supplies the remaining points.
- For boundary points with positive radii, minimizing Cartesian squared distance first over azimuth forces equal azimuths. Thus 3D distance to the torus boundary equals the meridional disk distance, exactly as required for (2.7).

### Section 3: analytic deformation, connected exterior and every possible rotation axis

- cos(3phi) is a single-valued real-analytic function on r>0. On fixed neighborhoods of the closures, r+epsilon cos(3phi)>0; the map and explicit radial-shift inverse are analytic diffeomorphisms.
- Changing cylindrical volume r dr dphi dz gives Cartesian Jacobian (r+epsilon cos(3phi))/r>0. On the defining level, radial and z derivatives cannot both be zero. Connected analytic boundary and solid-torus topology follow.
- For |z|<=1, each ray's closed forbidden interval is exactly the displayed interval; a point below it moves to the axis and then above |z|=1, and a point above it moves to a radius larger than every forbidden interval and then to that same connected far region. The z=+-1 degenerate interval and the axis cause no obstruction. Hence the complement of the closed torus is connected.
- C3 symmetry fixes the centroid's horizontal coordinates to zero and z-reflection fixes its vertical coordinate to zero. The real symmetric second-moment matrix has form diag(A,A,C).
- A=(1/2) integral r^2 >=(1/2)(R-1-epsilon)^2 volume >volume>=integral z^2=C, since R>=4, epsilon<1/4 and |z|<1.
- A full rotational axis of a bounded invariant domain contains its centroid. A symmetric moment tensor commuting with all such rotations must have equal eigenvalues on the axis-perpendicular plane. For spectrum A,A,C with A!=C, only the z-axis qualifies. Its nonconstant outer radial boundary R+1+epsilon cos(3phi) excludes it.

### Section 4: fixed-space norm-resolvent convergence and exact conjugate degeneracy

- V_epsilon is unitary by the displayed positive Jacobian, maps Dirichlet form domains bijectively onto H_0^1(T_0), and uses a real C3-invariant multiplier.
- The energy after f composed with F=v/sqrt(J) is a smooth small perturbation of the reference form. Bounded DF, DF inverse, J and their derivatives make the gradient-plus-mass norm uniformly equivalent to H1. Thus the shifted forms are uniformly coercive and their difference is O(epsilon) on H1 times H1.
- Subtracting the weak equations gives a_epsilon(S_epsilon f-S_0 f,w)=(b_0-b_epsilon)(S_0 f,w). Testing with w equal to the difference and using the fixed solution H1 bound proves (4.1), hence L2 operator-norm convergence.
- A fixed circle around s_* avoids both 0 and the remaining spectrum of compact self-adjoint S_0. Neumann inversion is uniform on the circle, and contour integration proves P_epsilon->P_0 in operator norm.
- The contour encloses finitely many real eigenvalues and its Riesz projection is orthogonal. Norm difference <1 gives injections between the two ranges; one range has dimension two, so both do.
- The fixed rotation T commutes with F, J and the pulled form. S_epsilon and its spectral subspaces are invariant under T and complex conjugation. P_epsilon restricted to E_0 is an invertible intertwiner, so precisely one copy of each distinct character zeta and conjugate(zeta) survives.
- S_epsilon preserves each one-dimensional character space and acts by a real scalar there. Conjugation interchanges these spaces and forces the scalars to be equal. Therefore the full cluster is one exact real eigenvalue with real multiplicity two.
- Norm convergence of positive compact resolvents also preserves the number above fixed positive thresholds in the neighboring gaps. The original single lower Dirichlet eigenvalue stays below the cluster; no additional eigenvalue can enter it. Thus the cluster occupies exactly eigenvalue positions 2 and 3.

### Section 5: actual eigenfunction and uniform convergence at the boundary

- P_epsilon u_0 is nonzero for small epsilon by projection convergence. Normalization tends to one and preserves its zeta character. The entire rank-two range is a single eigenspace, so this vector and its physical pullback are actual eigenfunctions.
- w_epsilon=v_epsilon/sqrt(J_epsilon) has zero Dirichlet trace and converges in L2 to u_0; its pulled equation has real smooth uniformly elliptic coefficients converging in each fixed C^s norm to those of -Delta.
- Fixed-epsilon boundary regularity gives smoothness up to the fixed boundary, allowing all high Sobolev estimates to be applied before obtaining uniform bounds.
- The coefficient difference maps H^{s+2} to H^s with O(epsilon) norm. Substitute L_0 w=lambda_epsilon w+(L_0-L_epsilon)w into (1.1) and absorb its highest-order norm for each fixed s. lambda_epsilon stays bounded by spectral convergence.
- Starting with a uniform L2 bound, s=0 gives H2 and s=2 gives H4 uniformly. For example, interpolation gives H3 convergence from L2 convergence and the H4 bound; H3 embeds into C1 on a smooth bounded three-dimensional domain. This establishes the claimed whole-closure convergence with finitely many positive smallness thresholds.
- Arbitrarily high fixed smoothness can be handled similarly, but no intersection of infinitely many thresholds is needed for the theorem's one epsilon_0.

### Section 6: uniform interior zero exclusion and boundary normal data

- The error e=w_epsilon-u_0 vanishes on the reference boundary. In a smooth tubular collar the inward normal segment has length exactly the boundary distance, yielding |e|<=||grad e||_infinity dist.
- Outside that collar dist is bounded below by a fixed positive number; the C0 error gives the same estimate with a fixed geometric factor. Combining with |u_0|>=c_0 dist and C1 convergence gives (6.1) uniformly through arbitrarily thin collars.
- The reverse triangle inequality now gives |w_epsilon|>=|u_0|/2>0 at every interior point. Diffeomorphism transfer proves zero-freeness on the moving domain.
- At the reference boundary all tangential derivatives vanish, and grad u_0=(partial_nu q)exp(i phi)nu. The Hopf derivative is continuous and nowhere zero on a compact boundary, giving a positive minimum in modulus.
- The chain rule DF_epsilon^{-T}grad w_epsilon and uniformly converging pulled outward normals show that the actual physical normal derivative composed with F_epsilon converges uniformly to partial_nu u_0. Its positive minimum persists. This uses no complex maximum principle.

### Section 7: interior periods, boundary winding and real eigenspace

- The straight complex homotopy from u_0 to w_epsilon cannot meet zero because |w_epsilon-u_0|<=|u_0|/2 on the whole open reference domain. On the oriented core u_0=q(R,0)exp(i phi), of degree one.
- A nonvanishing smooth complex loop has integral Im(du/u)=2pi times its degree. Diffeomorphism transport gives (7.1) for the smooth perturbed core.
- The meridional contraction to (R,0) stays inside the disk, fixes the core and induces the solid torus retraction. Since Im(du/u) is closed and locally an argument differential, all loop periods are integer multiples of the core period and all integers are attained. The full group is exactly 2pi Z and no continuous real phase lift exists.
- At the outer equatorial longitude the reference normal derivative is q_r(R+1,0)exp(i phi), with its real factor strictly negative. It therefore has degree one; uniform boundary-normal convergence yields a zero-free straight homotopy on the pulled boundary loop.
- u_epsilon and its conjugate have distinct C3 characters and are independent. They span the two-dimensional complex eigenspace, equivalently Re u_epsilon and Im u_epsilon span the real eigenspace. Any real local dependence analytically continues and contradicts character independence.

### Section 8: current extension, every-plane flux, reversal and countable exceptional slices

- Differentiation gives div Im(conjugate(u)grad u)=Im(|grad u|^2-lambda|u|^2)=0 because lambda is real. Smooth boundary zero trace makes the current itself zero on the boundary.
- The zero extension is continuous and compactly supported. Integration by parts gives integral j dot grad(phi)=0; compact support also permits noncompact smooth coordinate functions by inserting a cutoff equal to one near the closure. Thus the extension has distributional divergence zero and integral j=0.
- For a fixed unit e, the plane integral f_e(t) of the extended j dot e is continuous by dominated convergence over a fixed bounded transverse set and compactly supported. Fubini in (8.1), with phi=eta(x dot e), yields integral f_e eta'=0. Therefore f_e is a constant distribution and continuity plus compact support makes it zero at every level, including nonregular boundary levels.
- For u_0=q exp(i phi), its meridional derivatives contribute real products and its angular derivative gives j_0=q^2 e_phi/r. The x components at core angles pi/2 and 3pi/2 are respectively -q(R,0)^2/R and +q(R,0)^2/R.
- C1 convergence after pullback and DF convergence preserve these two strict signs for every sufficiently small epsilon, and continuity supplies nonempty interior open sets of each sign.
- h=j_epsilon dot e_x is real analytic as a real polynomial in the real/imaginary parts of u and its derivatives, and it is not identically zero. No open product box in the connected domain can have h identically zero by analytic identity.
- A countable cover by product boxes exists. In each box some fixed transverse point y_n has t->h(y_n,t) not identically zero; its one-variable analytic zero set in I_n is discrete and countable.
- For every level where the entire nonempty domain slice is zero, select any box meeting that slice. Its chosen line is defined at the same t and also zero there, so the exceptional levels lie in the union of the chosen countable zero sets.
- Every remaining level in the open projection has a nonzero value and total plane flux zero. If the opposite sign were absent, continuity would give a strictly nonzero total flux from an open subset of the plane. Thus both strict signs occur on relatively open nonempty subsets. The proof covers all nonempty domain levels outside a countable set and hence implies the stated transverse-level version.

### Section 9: local single angular character excludes every axis

- An infinitesimal rotation about any affine line has real affine, hence analytic, coefficients. If (X-c)u=0 on an interior open set, this analytic function vanishes throughout the connected domain.
- For any interior starting point, the connected component of times whose orbit remains inside is an open interval containing zero. The chain rule yields d/dt u(R_t x)=c u(R_t x) there and hence the exact formula exp(ct)u(x).
- At a finite endpoint the orbit has a limiting point in the closure; it cannot remain in the interior by openness and maximality, so it lies on the boundary. Boundary continuity then forces value zero, whereas exp(ct)u(x) has a finite nonzero limit since u(x)!=0. This is a contradiction.
- Both endpoints are infinite, so every full rotational orbit of every interior point stays inside. Rotations and inverse rotations imply equality of domains. This contradicts the all-axis symmetry exclusion from section 3.
- No integrality restriction on c and no statement about a higher-order polynomial in X or infinite Fourier support is needed or inferred.

### Section 10: prescribed k,d, eigenvalue position and one common epsilon interval

- For every unit d, an orientation-preserving orthogonal map Q_0 with Q_0 e_x=d exists. Dirichlet lambda_epsilon>0, so a_epsilon=sqrt(lambda_epsilon)/k is defined and positive for every k>0.
- The chain rule gives Delta_x W=-lambda_epsilon a_epsilon^{-2}W=-k^2 W. All Dirichlet eigenvalues scale by the same positive a_epsilon^{-2}, preserving exact multiplicity, ordering and isolation.
- The similarity is a diffeomorphism and conjugates rotations about arbitrary lines while preserving their angular parameter. It therefore preserves topology, analytic boundary, connected exterior, all-axis exclusion and the absence of local angular identities.
- W is exactly the composition with the inverse similarity, so interior zero-freeness, phase integrals and degree persist. Boundary normal derivatives are multiplied by positive a_epsilon^{-1}, preserving their nonvanishing and longitudinal winding.
- J(x)=a_epsilon^{-1}Q_0 j(y), y=Q_0^{-1}x/a_epsilon. Its projection onto d is a_epsilon^{-1} j(y) dot e_x. Plane levels correspond by t=a_epsilon s, preserving the countable exceptional set, the strict signs and vanishing flux. Compact support, continuity, zero divergence and zero integral persist.
- The order-three rotation becomes Q_0 R Q_0^{-1} with the same zeta character. Only finitely many positive smallness thresholds are needed (including H4-to-C1 regularity), so their minimum with 1/4 gives one positive epsilon_0 valid for every epsilon in its interval.

### Section 11 and SOURCE_AUDIT.md: scope and noncarrying provenance

- The proof claims exactly an interior auxiliary cell satisfying the six enumerated properties. It supplies no exterior Helmholtz field, complete matched Cauchy data, incident coefficient-one normalization, outgoing remainder, obstacle pair, or original uniqueness result, and explicitly says so.
- The first unproved physical implication is promotion of the auxiliary interior field to an exact globally compatible connected-exterior coefficient-one incident plane plus outgoing field. This is outside the stated auxiliary theorem, not an internal missing proof step.
- The past undeformed diagnostic, input hashes, earlier access reports, alternative interpreter use and prior workflow history in the source appendix are provenance assertions, not carrying mathematical premises; no earlier result or verdict was accessed or relied upon.
- Morrey–Nirenberg is expressly not imported and boundary analytic continuation is unnecessary. Showalter's two actual regularity references are sent to the required independent reference-check stage.
- No substantive or textual mathematical error was found in the root's full sequential reading. Acceptance is deferred until independent reference checking and adjudication of cross-check records are complete.

### Independent cross-check: spectral_boundary_audit

- Independently reproduced corrected Hopf sign, square-root-r potential and every spectral bound.
- Independently verified rank-two stability and exact conjugate-character degeneracy.
- Uniform H4 plus L2-to-H3 interpolation gives C1 convergence; whole-collar distance estimate excludes every interior zero.
- At reference boundary the actual normal derivative satisfies partial_nu_e u_e(F_e x)=partial_nu_0 w_e(x)*|DF_e^{-T}nu_0|, making persistence explicit.
- The resolvent-conjugation phrase refers to real-shift S_e, as defined. For nonreal spectral parameters conjugation changes the parameter, but spectral projections are real; no error results.

### Independent cross-check: geometry_current_audit

- Independently reconstructed analytic geometry, connected exterior paths, centroid and the unique-axis moment argument.
- Verified primitive phase group and boundary normal degree through zero-free homotopies.
- Verified continuous compact current extension and zero flux at every plane via distributional derivative and continuity.
- Reconstructed countable exceptional slices from a countable product-box cover and nonzero one-variable analytic restrictions, then both strict signs from zero total flux.
- Verified local angular identity continuation and contradiction at any finite orbit exit.
- Checked all fixed k,d quantifiers, positive scaling, transformed slice countability and finitely many epsilon thresholds.
- Auxiliary theorem makes no exterior scattering or infinite Fourier-support assertion.

## External dependencies

The arXiv theorem search was queried first for both complete regularity statements. Its related hits did not identify the cited text and were not substituted for it. Built-in web search then located the actual [Showalter primary text](https://fa.ewi.tudelft.nl/~sweers/papers/Showalter.pdf). Theorem III.6.4 is on printed p.82 and III.6.5 on p.83; the hypotheses of III.6.1, form (6.1), and the definition of k-regular were also inspected.

The source concerns global weak Dirichlet solutions with a smooth boundary and smooth strongly elliptic coefficients. These conditions hold on the fixed reference domain and each fixed deformed domain. The source states regularity membership. On the fixed domain, bounded invertibility of the Dirichlet Laplacian upgrades it to the estimate used in (1.1). The proof itself supplies uniform perturbation bounds by absorption. Morrey–Nirenberg is explicitly not imported.

The original chapter URL and two PDF screenshot requests returned access errors, recorded in logs/REFERENCE_ACCESS.json. The mirror's exact theorem text was accessible. These operational failures supply no mathematical objection. Historical download hashes or earlier interpreter-use reports in the author appendix are noncarrying provenance and were not adopted as current verification evidence.

## Findings and first open arrow

Critical mathematical errors: 0. Mathematical gaps: 0. No substantive or textual mathematical error was found. No first unsupported line remains within the auxiliary theorem.

The first open physical arrow is: auxiliary interior field -> exact globally compatible coefficient-one incident plane plus outgoing field on a connected physical exterior. This lies outside the submitted theorem. No physical obstacle pair, original uniqueness conclusion, global continuation, or infinite Fourier-support claim is established.

## Reproducibility and evidence

Read the supplied statement and sections 1–11 in order, then inspect STATEMENT_CHECKS.json for the recorded small deductions and REFERENCE_CHECKS.json for exact citation applicability. Re-run the two stored queries in logs/arxiv_theorem_search.json before the recorded web fallback if refreshing source access. Verify the named primary-text pages and the fixed-domain bounded-inverse implication. No numerical approximation, executable mathematical computation, or formalization is a carrying premise.

Two separate nonauthor cross-checks independently reconstructed the spectral/boundary and geometry/current arguments. Their reasoning was adjudicated against the proof, rather than treating agreement as proof. Memory channels under ../../memory/20260908T201909Z_a46c7ae89167 preserve the chronological checks, reference diagnostics and final report.

The final required JSON is verification.json; STATE_DELTA.json records this scoped audit only. CHECKSUMS.sha256 covers the output artifacts. No branches, control files, other workspaces, Device B, runtime packages, or Goal status were modified.

