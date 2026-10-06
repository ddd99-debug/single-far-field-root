# FIRST_REPORT — independent nonauthor R1

## Identity, frozen object, and disposition

Role: independent NONAUTHOR R1 for C120 / c018_topology/T025. No descendants were created. The dispatch requested gpt-6-astra, reasoning effort ultra, fork_context=false. Those are the requested settings; this review has not independently inspected or tested backend selection. Hidden backend and global queue: UNKNOWN.

RH_MODE: AUDIT_RH, restricted here to the authorized independent mathematical review. History visibility: the supplied review charter and all of review_packet002; no author reports, peer reports, root review notes, conversations, historical acceptance, or verification-service verdicts.

Terminal verdict: **CHECKPOINT**.

This is a completed independent review, not a verification-service return or a root promotion.

- **A — correct scoped argument.** I independently reconstruct the focal-density realization, support identification, and remaining confocal contradiction. I find no carrying false implication or missing mathematical lemma at the explicitly declared standard smooth-domain PDE/Sobolev/spectral dependency level.
- **B — correct scoped construction, with a false overbroad auxiliary sentence and minor clarification requests below.** The exact shell family and its positive tensor follow from the supplied seed, full spectral projection, nonzero implicit-function rank, and exact first variations. The result concerns genuine shell eigenfields. It does not produce the physical original-plane normal data.
- **Service status: NOT_SUBMITTED.**
- **Formalization: NOT_FORMALIZED.**

The distinction matters: a mathematical finding in this report does not supply service acceptance, a matched obstacle pair, general CB/SC uniqueness, or worldwide novelty.

All nine mathematical Markdown files were read completely, including ENDPOINT_DETAIL_A.md, as were BINDING.json and SOURCE_BINDINGS.json. Every one of the ten entries listed in BINDING.json matches both its declared byte count and SHA-256. BINDING.json itself has SHA-256:

e1e9e473c8d46ab6337316098216048f8f5399ecc4057aab81b870b07cf76e7c

The complete exact byte inventory is PACKET_BYTE_BINDINGS.json. I verified the packet, not the historical originals named inside SOURCE_BINDINGS.json. No optional historical source was needed or opened.

## A — statement, hypotheses, and dependency boundary

The statement checked is STATEMENT_A.md in full: at the original fixed k>0 and coefficient-one incident plane with direction d, equality of complete complex farfields for two materials D(z,f,a), with the same axis parallel to d, z real, f>0, and a>1, implies equality of all three parameters. No nesting assumption is needed. The incident plane is unchanged between the two bodies.

The proof works after the common rotation and positive scaling to k=1 and d=e3. Its dependencies are the smooth exterior Dirichlet problem with the radiation condition, bounded fixed-body Dirichlet-to-Neumann map, ordinary trace and elliptic estimates, compact self-adjoint spectral theory for the spherical angular operator, ODE uniqueness/Frobenius theory, and elementary holomorphic/Fourier uniqueness. These are the stated standard dependencies, not an imported special inverse-scattering theorem.

The class contains smooth ball-like spheroids with connected whole boundaries and exteriors. It excludes f=0, different axes, arbitrary radial bodies, and arbitrary SC/CB materials. Neither a uniform inverse estimate as f or a varies nor an assertion about a nonspheroidal second zero wall follows.

## A — independent reconstruction

### A1. Fixed-body exterior map and complete separated system

The outer spherical DtN is the complete outgoing multiplier h_l'(R)/h_l(R). Its imaginary part, the outgoing flux, and unique continuation give exterior uniqueness without excluding interior Dirichlet eigenfrequencies. Comparing it to the exterior Laplace DtN gives the stated Fredholm construction and finite fixed-domain norm H^(1/2) to H^(-1/2). The total field on that outer sphere has the forcing (partial_r-Lambda_out)p; the argument does not make the total field outgoing.

In prolate coordinates the metric gives exactly equation (2.1). The wall and the fixed plane are invariant under rotations about e3. Exterior uniqueness therefore makes the actual solution axial; the unused azimuthal modes vanish because of this symmetry of the actual problem.

The angular operator is the Legendre operator plus the bounded potential f^2 eta^2. Min-max gives

n(n+1) <= lambda_n <= n(n+1)+f^2.

The regular spherical domain rules out the logarithmic endpoint solution. The endpoint flux argument shows S_n(1) and S_n(-1) are both nonzero: zero regular endpoint value and zero flux would force local vanishing and hence identically zero. The weighted Wronskian proves one-dimensionality at an angular eigenvalue. This is angular simplicity only, not a claim about general three-dimensional shell eigenvalues.

For the radial equation, P_n(1)=1 is the regular solution. With Z=sqrt(xi^2-1)H_n, direct differentiation gives the potential

Q_n=(f^2-lambda_n)/(xi^2-1)+1/(xi^2-1)^2.

It is integrable at infinity for each fixed n. The outgoing branch has the stated normalization, conserved positive flux f, and no zero on xi>1. A zero logarithmic coefficient B_n at xi=1 would make H_n regular and force zero flux there. Thus B_n is nonzero. The limiting weighted Wronskian is 2B_n, giving (3.5) with the displayed sign.

The actual plane projection I_n is analytic at xi=1 and solves this same radial equation. Hence I_n=I_n(1)P_n. Twice integrating its defining oscillatory integral by parts gives the two endpoint terms in (3.6). The incoming coefficient is -S_n(-1)/(if), and cannot vanish. These are coefficients of the original plane, not adjustable mode controls.

Projection of the existing outgoing scattered field gives (3.7). The normalization of H_n changes the scattered coefficient but never the incoming coefficient. This step is valid on each body's own exterior and does not postulate a physical fluid in its solid.

### A2. All-order estimate, with the order of choices retained

The regular integral equation in tau=arcosh(xi) gives

|P_n(a)|+|P_n'(a)| <= C_(f,a)(1+n) exp(C_(f,a)n).

For any fixed X>a and all sufficiently large n, lambda_n-f^2 X^2 exceeds m(m+1), with m=floor(n/2). The Volterra kernel is nonnegative on [1,X]. Comparison with the regular Legendre equation gives P_n(X)>=L_m(X)>0. Integrating its elementary integral representation on 0<=theta<=pi/3 gives

L_m(X) >= (1/3)(X+(1/2)sqrt(X^2-1))^m.

Since |I_n(X)|<=sqrt(2), division by this positive P_n(X) bounds I_n(1), and multiplication by P_n(a) gives (4.4). The choice is **X first, then n above the X-dependent threshold**. For any desired exponential rate one can make X large, then absorb the finitely many excluded indices. No uniform estimate in X or geometry is being claimed.

The DtN ratio estimate also checks. The spheroid is the smooth affine image of a sphere; its surface density and h_xi(a,eta) are smooth positive bounded multipliers with bounded inverses. Interpolation gives ||S_n||_(H1/2)<=C(1+n)^(1/2). Pairing with the same function gives the reciprocal lower estimate in H^(-1/2), with the fixed surface density causing only a fixed constant. Multiplication by h_xi^(-1) preserves this lower estimate. Applying the fixed-body DtN to the exact separated outgoing field therefore yields

|H_n'(a)/H_n(a)| <= C_(f,a)(1+n).

Combining this with the weighted Wronskian gives at most exponential growth of B_n/H_n(a). The arbitrarily fast exponential decay of I_n(a) then proves the same arbitrarily fast decay of d_n. There is no finite angular cutoff.

### A3. Density realization and both endpoints

The supplement ENDPOINT_DETAIL_A.md is sufficient for the endpoint regularity used in the logarithmic argument. Integrating the angular ODE from the closer endpoint gives

|S_n'(eta)| <= (lambda_n+f^2)||S_n||_infinity.

Indeed (eta+1)/(1-eta^2)=1/(1-eta)<=1 on [-1,0], and the reversed endpoint calculation gives 1/(1+eta)<=1 on [0,1]. Elliptic H2 bounds give the stated polynomial supremum bounds. Thus the density series and its first derivative converge uniformly on the closed interval. In particular h is Lipschitz and lies in L2(-f,f).

For the kernel exp(iR)/R, without a 1/(4pi) factor, the exact Newton integral is log((xi+1)/(xi-1)). At eta=1 or -1 it follows directly by the endpoint logarithm, so the majorant includes both poles. For interior eta, replacing h(t) by h(z) in the Newton integral incurs at most 2f times the Lipschitz constant; replacing exp(iR) by 1 is also uniformly bounded. Dividing by log(xi-1) therefore gives -h(f eta). The logarithmic majorant controls the whole angular interval and permits dominated projection. It is not necessary to interchange an endpoint derivative with the infinite sum.

Consequently c_n B_n=-d_n. This yields exactly the physical scattered coefficients (3.7). Completeness and smoothness give the whole trace -p at xi=a, including the spheroid's two physical poles, which are separated from the source segment. Exterior uniqueness identifies this explicit line-source field with the actual response. The integral is a continuous L2 source density, not a finite point-source approximation.

### A4. Full support, Fourier identification, and confocal exclusion

On any sufficiently small complex neighborhood of a compact interior eta interval, the first-order system for (S_n,S_n'/(n+1)) has matrix size at most C(n+1). Its solutions have at most exp(Cn) growth from polynomially bounded initial data. The already proved decay of d_n gives normally convergent holomorphic sums. This proves the needed analyticity on the open real segment; endpoint holomorphic continuation is unnecessary.

The density cannot be identically zero: otherwise the scattered field would vanish and the nonvanishing plane could not meet the Dirichlet wall. A nonzero analytic function on the connected open segment cannot vanish on an open subinterval. The zero-extended density therefore has essential support exactly [-f,f], including both endpoints as support points.

For center z0, the physical source is multiplied by exp(i z0), and its density is exp(i z0)h_0(t-z0). Its farfield is therefore exp(i z0)exp(-i omega_3 z0)F_0(omega). This preserves both the translation phase and the fixed incident coefficient.

The kernel convention in the proof gives

F(omega)=integral h(t)exp(-i omega_3 t)dt.

Compact support makes this transform entire. Equality on omega_3 in [-1,1] gives equality everywhere by the identity theorem, and then equality of the densities by Fourier uniqueness (or the stated polynomial-density argument). Equal essential supports identify z and f. No field is evaluated in the opponent's solid; the objects compared here are the separately established explicit source representations.

For the remaining a<b with identical center and focus, equality of densities supplies one explicit field outside the focal segment. Its zero traces on both walls come from its identification on each own exterior. For any n with lambda_n>f^2 b^2, integration of the exact radial equation gives

integral_a^b [(xi^2-1)|v_n'|^2+(lambda_n-f^2 xi^2)|v_n|^2] dxi=0.

Thus v_n vanishes on the interval and everywhere on xi>1 by ODE uniqueness. This contradicts the original plane's nonzero incoming coefficient, which no outgoing multiple of H_n can cancel. The fixed translation phase is nonzero and changes nothing. Low-degree shell resonances and their multiplicities are irrelevant. It follows that a=b.

**A's first unsupported carrying arrow:** none found within the stated dependency boundary. The focal-support step is additional mathematics beyond the reproduced old confocal argument; it is not that argument under renamed parameters.

## B — statement, hypotheses, and dependencies

The statement checked is the existence of an actual smooth real analytic, strictly nested, positive radial shell and a complex field in its complete Dirichlet eigenspace at eigenvalue 1 for which the two material-normal tensors are equal and positive definite.

The geometry is axisymmetric, but no common equatorial reflection is imposed. The full-space seed eigenspace is eight-dimensional. The construction selects exact axisymmetric eigenfields within the full eigenspace, not a finite-mode approximation. No assertion that both individual walls must be nonspherical is needed: the inner wall is nonspherical for nonzero epsilon, which suffices for a nonspherical shell. The proof does not establish that eta(epsilon) is nonzero for every small epsilon, and its declared existence statement does not require that extra assertion.

Dependencies are the explicit Bessel recurrences and Wronskians, spherical harmonic completeness, the real analytic compact-resolvent perturbation theory of an actual pulled-back Dirichlet Laplacian, elliptic regularity, and the real analytic implicit-function theorem. The old dynamic C104 inverse/cost theorem is not used.

## B — independent reconstruction

### B1. The physical necessary sign and exact shell transfer

For the actual soft-wall field U=exp(iz)+s, W_e=(partial_e-i e_3)U annihilates the incident wave. Its farfield is i e.(omega-e3) F_far. On the wall, grad U=nu q and the PDE gives partial_nunu U=-Hq. Differentiating tangentially gives the displayed normal derivative of W_e. Its imaginary wall flux is

(e.nu)e.J(q) - (e.nu)e_3 |q|^2.

The curvature term is real. The exterior Green identity therefore gives exactly e^T M(q)e equal to the nonnegative farfield integral in the packet, with its minus pressure sign. A nonzero farfield is forced by the nonvanishing plane and the zero wall. Continuity alone supplies an open patch on which it is nonzero; no nonzero e.(omega-e3) vanishes on such a patch. Hence the actual physical tensor is positive definite.

For a shell eigenfield, divergence of the stated real stress tensor is zero. On a zero wall its traction is |q|^2 nu/2. The shell outward normal at the inner wall is minus the material normal, so the integrated identity gives F_B=F_A.

Applying the imaginary Green identity to partial_e v gives C_B=C_A. At the inner wall the shell normal changes sign, while replacing q_A by -q_A leaves |q_A|^2 and J(q_A) unchanged. Thus the transfer signs in both identities are correct. No outgoing field, incident source, or two-mode assumption enters this shell identity. It yields M_B=M_A for the same actual eigenfield.

### B2. Complete exact seed, not merely its two selected axial modes

From the formula for T, 2T^2+15T+75=20pi^2 and 0<T<5. With b=a+2pi and ab=T, the bounds in the packet imply 0<a<5/6 and 6<b<7. Also

(a+b)^2=(2T^2+35T+75)/5.

I independently regenerated the polynomial recurrences through degree six using exact rational arithmetic. All displayed Q_0,...,Q_6 agree. The actual code and output are saved in exact_checks.js and exact_checks.actual_output.json. In particular the positive part of Q_6 is bounded by 1912470 T^2, which is smaller than its displayed negative 3206385 T^2 term. Thus degrees 1,2,4,5,6 are nonresonant, and precisely degrees 0 and 3 among these resonate.

For every l>=7, b^2<49<l(l+1), so the integrated radial energy is strictly positive for a nonzero function vanishing at a and b. This excludes the entire high-degree tail, not a finite computation over it. For each l, fixing the zero trace at a leaves a one-dimensional radial solution space at frequency 1. Spherical completeness therefore gives exactly 1+7=8 spatial eigenfunctions at the seed, and exactly two in the axisymmetric sector.

The Wronskian gives gamma=-a^(-2). At the resonant outer endpoint the Bessel vectors are proportional. Their Wronskians give phi_l'(b)=-1/(b^2 E_l). This verifies alpha=-(ab)^(-1) and beta>0 from the explicitly negative E_3. The outgoing notation H_l can be read as j_l+i y_l; its real-axis nonvanishing is the same Wronskian fact. The unused seed lines involving M0 are not a premise of this construction.

### B3. Actual spectral pullback, multiplicity, and rank

A mass term must accompany an energy pullback. I checked the standard operation meant by PROOF_B line 49 as follows. For a radial diffeomorphism Phi_theta from the fixed shell to the changed shell, put J_theta=det D Phi_theta. The pulled-back forms are

m_theta(w,z)=integral J_theta w z,
a_theta(w,z)=integral J_theta (D Phi_theta^(-T) grad w).(D Phi_theta^(-T) grad z).

They define a_theta= lambda m_theta. Equivalently conjugation by J_theta^(1/2) gives a self-adjoint family on fixed L2. A construction that changed a_theta while holding the unweighted physical mass incorrectly fixed would not be the claimed operator. The packet specifies the pulled-back Dirichlet Laplacian and real orthonormal spectral basis, so the genuine mass-and-energy interpretation is the applicable one. Printing both forms would improve auditability; it does not require a new mathematical hypothesis.

The radial map can preserve axisymmetry. The axisymmetric subspace remains invariant although equatorial reflection is broken. An isolated contour about the seed eigenvalue has rank two in that subspace; the full seed contour has rank eight. The proof only uses the former for its construction and does not delete other physical modes. The analytic spectral projection, transported real basis, and positive Gram inverse square root give an exact symmetric matrix K.

At the double seed eigenvalue, first derivatives of K are the Hadamard bilinear form on the seed eigenspace; first-order orthonormal gauge changes do not affect them.

- In the sigma direction, the l=0 radial eigenvalue with interval length 2pi remains 1. For l=3 the substitution psi=r phi and translation of the interval leave the varying potential 12/(r+sigma)^2. Differentiation gives exactly the strictly negative quotient in line 55. The off-diagonal term vanishes by angular orthogonality.
- The outer eta P3 direction has off-diagonal derivative -b^2 alpha beta integral(P3^2)/(||u0|| ||v0||), which is nonzero. Its two diagonal terms integrate P3 and P3^3 and vanish.
- The inner epsilon P1 direction has the opposite inner-wall Hadamard sign, but each of its three angular integrals is zero. The products are P1, P1 P3^2, and P1 P3.

Hence the derivative of (K11-K22,K12) with respect to (sigma,eta) is invertible, and its epsilon derivative is zero. The implicit-function theorem supplies the exact analytic family with sigma'=eta'=0, and the common eigenvalue has lambda'=0. Scaling by sqrt(lambda) gives eigenvalue lambda/(sqrt(lambda))^2=1. This also has zero first derivative at the seed. The calculation uses an exact resolvent projection of the changing operator, not just a projected approximate PDE.

### B4. Source-independent gauge and actual first variations

The two selected eigenfields can be kept real. Their physical L2 normalization and orthogonality can be preserved. On differentiating their inner products, the moving-domain boundary terms vanish because the seed eigenfields have zero trace. Normalization removes the diagonal kernel components of their Eulerian derivatives, and a real basis rotation removes the remaining skew mixing. The arbitrary constant norms of the stated seed fields can then be restored. This verifies the claimed gauge without identifying any coefficient with a physical incident amplitude.

Because lambda'=0, the Eulerian derivatives satisfy the seed Helmholtz equation. The inner material moves with radial velocity P1, giving boundary values -gamma P1 for u1 and -gamma P1 P3 for v1; the outer first velocity is zero. The exact identity

P1 P3=(3/7)P2+(4/7)P4

explains all their forced degrees. Any homogeneous ambiguity is in the already removed seed kernel; there are no missing additional resonant modes in the axial sector.

The radial solution with value 1 at a and 0 at b has derivative at b

t_l=1/(b^2 phi_l(b)).

For example this follows by normalizing j_l(r)y_l(b)-y_l(r)j_l(b) by -phi_l(b), then using its derivative -1/b^2 at b. This checks the sign, not just the size, of t_l.

The outer displacement, its normal derivative as a function of angle, and its area variation are zero to first order. Thus the complete first derivative of the actual outer normal is exactly partial_r u1 or partial_r v1 there; no omitted first-order surface or normal term is being set to zero without a reason. It follows that A1=-gamma t1, B2=-(3/7)gamma t2, and B4=-(4/7)gamma t4, as displayed.

Analytic dependence of the exact eigenspace and elliptic regularity on the smooth fixed pullback yield analytic eigenfields in every needed finite Sobolev order and hence the indicated boundary C1 remainders. The geometry itself is also analytic. Consequently the O(epsilon^2) tensor remainders concern actual full fields and surfaces. Only the first derivative has this finite angular support.

### B5. Tensor derivatives and strict positive sign

For axial data on the round outer wall, the azimuthal integral gives the displayed formula for c and F_z. For q=q_u+i q_v, the imaginary current is q_u partial_mu q_v-q_v partial_mu q_u. At the seed its contribution to c vanishes. Its first variation uses exactly

integral mu(1-mu^2)(mu P3'-P3)=4/7,
integral mu(1-mu^2)P2'=4/5,
integral mu(1-mu^2)P4'=0.

These were independently checked in the saved exact computation, as were the pressure integrals 2/3, 6/35, and 8/63. Substitution gives

c'(0)=(4pi b/7)gamma[beta t1+(3/5)alpha t2].

Both t1,t2 are positive and t1/t2=(9+3T)/T>3. The elementary bounds imply beta/|alpha|>(5/3)b/a^3>1, so the bracket is positive. With gamma<0, c'(0)<0; write K=-c'(0)>0.

For the real u field, direct differentiation of the full outer pressure integral gives

F_z(q_u)=-P epsilon+O(epsilon^2),
P=(8pi b^2/3)alpha gamma t1>0.

The corresponding derivative R for q_v is finite. Taking the exact complex eigenfield u_epsilon-i tau v_epsilon^(real), with tau fixed and positive, reverses the current sign and gives

c=tau K epsilon+O(epsilon^2),
F_z=(-P+tau^2 R)epsilon+O(epsilon^2).

The real components make |q_u-i tau q_v|^2=q_u^2+tau^2 q_v^2, so no linear cross pressure term has been dropped. Choose tau with 2tau K+tau^2|R|<P, then choose epsilon>0 sufficiently small for this fixed tau. The transverse entries of M are positive, and its axial entry has strictly positive leading coefficient P-2tau K-tau^2R. The analytic remainders are dominated. Exact shell transfer gives the identical positive tensor on the inner wall.

The positive radial graphs are strictly nested for small parameters because the seed gap is 2pi, and both materials are ball-like with connected whole boundaries and exteriors. The inner graph a+sigma+epsilon mu is not a translated sphere when epsilon is nonzero: the odd part of a translated sphere would fix its translation, while its even square-root part would then be nonconstant. Thus this is indeed a nonspherical shell.

**B's first unsupported carrying arrow:** none found for the precise existence and tensor statement. Its first absent physical arrow is the separate equality of this outer normal with q_B[p], with the required outgoing original-plane extension. That equality is explicitly not claimed and is not needed for this sign-compatibility countertest.

## Findings requiring attention, classified by effect

### 1. False general wording in the auxiliary tensor definition; no failure of the actual B construction

DEFINITIONS_AND_INTERFACES_B.md line 11 says that for an axial wall C is diagonal of the indicated form and F is axial. An axial wall alone is insufficient: the data must also be axisymmetric.

A concrete counterexample to the sentence at that breadth is the unit sphere and the real smooth normal q(omega)=1+t omega_1, t nonzero. Then J=0 and C=0, but

F=integral_(S2) omega(1+t omega_1)^2 d omega=(8pi t/3)e1,

which is not axial about e3. This is within that file's initial definition for an arbitrary smooth complex q. It is not a counterexample to the shell theorem, whose chosen walls and eigenfields are all axial.

Required author correction: explicitly qualify both wall and boundary data as axisymmetric in line 11 and in the round-wall formulas. Every use in PROOF_B already satisfies this condition; no carrying repair has been supplied or accepted here.

### 2. Unsupported breadth in methodological prose

PROOF_B.md line 135 concludes that “More positivity identities alone will not supply the absent physical Cauchy identification.” The displayed construction establishes failure of the particular proposed universal sign obstruction based on M. It does not establish a theorem about every possible additional positivity identity.

Required author change: narrow that sentence to the demonstrated test, or identify it as a limitation of the present argument. This is outside the declared existence theorem and does not invalidate it.

The change to the proposed obstruction is nevertheless substantive and exact: an actual full shell eigenfield satisfies M_A=M_B>0. Therefore a claim that every radial shell eigenfield has incompatible M-sign is false. A stronger obstruction that additionally uses q_B=q_B[p] has not been refuted.

### 3. Clarification of standard pullback machinery

PROOF_B.md lines 49 and 67 should print or explicitly refer to the pulled mass as well as energy form, physical L2 orthonormalization, and the Eulerian meaning of the gauge. Their standard meaning gives the consistent reconstruction above; I did not find a mass-omission calculation in the packet. This is a request for explicitness, not a missing special spectral theorem or an additional parameter to make the rank work.

### 4. Documentary references and inventory

DEPENDENCY_SCOPE.md line 3 has the acknowledged obsolete seven/eight-file count; the actual packet requires nine Markdown files. DEPENDENCIES_AND_DELTA_A.md line 3 still refers to PROOF.md, which is not the packet filename. PROOF_A.md line 216 points to the composite STATEMENT.md rather than the exact STATEMENT_A.md. Correct these references when refreezing.

EXACT_SEED_B.md retains H_l and M0 notation from its source extract. H_l should be explicitly defined if retained; the M0 formula is unused for B and should be defined or marked as unused. These notational remnants do not enter the proved tensor sign or the all-degree seed exclusion.

No counterexample to A's theorem or B's declared existence theorem was found. No carrying theorem has been changed, and no carrying repair was authored or self-accepted by R1.

## Nearest-prior and delta assessment

The supplied mathematics itself separates the mechanisms.

For A, the confocal radial energy contradiction presupposes equal center and focus. It cannot by itself identify changed focal segments. The new source-density realization, its analytic full support, and Fourier identification genuinely remove those equal-center/equal-focus hypotheses inside the same-axis prolate class. This is a mathematical scope increment relative to the reproduced predecessor mechanism.

For B, the old exact seed supplies an eight-dimensional round eigenspace, its axial rank two, and nonresonance elsewhere. The present construction adds exact nonspherical geometry, persistence of a double axial eigenvalue using an invertible rank calculation, and the sign computation for actual normals with a controlled remainder. The seed alone does not establish those conclusions. No physical q_B is assigned freely: tau selects a legitimate shell eigenfield solely for a necessary-sign compatibility test.

I did not inspect the full historical corpus and did not verify that the provenance paths contain byte-identical historical originals. SOURCE_BINDINGS.json's own bytes are verified, but its descriptions are not historical proof by themselves. Worldwide novelty and full-corpus priority remain UNKNOWN. Neither result supplies an original-plane matched pair or a general CB/SC result.

## Computation, requests, and reproducibility

No search, memory, branch, verifier, formalization, model test, descendant, Goal, Git, account, database, installation, or service-change request was made. Known denial paths were not retried. No private mathematics was uploaded publicly.

The sole mathematical computation is a small exact rational identity check: Bessel-polynomial recurrences for degrees 0 through 6, a rational sign bound for Q6, and the finite Legendre integrals already displayed in B. The infinitely many degrees l>=7 are excluded analytically, not scanned. No floating scattering, spectral scan, optimization, continuation, or numerical root was attempted.

An initial invocation of the unqualified python command returned process exit 9009 and no mathematical output. It did not run the script successfully. The source, empty stdout/stderr, and actual run record are retained. This is an execution failure, not contrary mathematical evidence.

I then executed the exact saved JavaScript expression using the available functions.exec V8 runtime. Coefficients and integrals use BigInt reduced fractions. All assertions passed; exact_checks.actual_output.json is the actual returned result, not an expected-result fixture. Integer array indices alone use ordinary Number arithmetic. No additional package was imported.

After the successful exact run, the user supplied an installed Python executable path as execution information only. It was not invoked or read, and no PATH/configuration change was made. The successful exact check was not rerun merely to consume that alternative.

To reproduce the arithmetic, evaluate the expression in exact_checks.js in a JavaScript runtime with BigInt support and inspect its returned object. The retained exact_checks.py is an equivalent standard-library implementation but is explicitly **not** an executed-success dependency of this report. Read the exact packet files named in PACKET_BYTE_BINDINGS.json for the analytic reconstruction.

Read/exposure metadata and the execution-path message are preserved separately. The original packet remains unchanged. FIRST_REPORT.md is frozen before any peer, author-report, historical-verdict, or service-verdict access; no such later access is planned.

## Closeout boundary

This independent report is finished. There are no owned authors, reviewers, descendants, model requests, or service requests to join or close.

The next concrete action belongs to the lead: address the identified wording and reference corrections, freeze any edited object with new byte bindings, and obtain the separately authorized remaining review/service handling. This report neither edits that object nor grants later bytes inherited acceptance.

