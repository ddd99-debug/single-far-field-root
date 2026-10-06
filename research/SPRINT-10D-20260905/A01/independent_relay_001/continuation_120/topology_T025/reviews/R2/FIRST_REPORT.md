# FIRST_REPORT — independent NONAUTHOR R2

Review identity: C120 / c018_topology/T025 / review_packet002.
Requested model/effort: gpt-6-astra / ultra. Actual hidden backend and global queue: UNKNOWN; no model test was made.
Role: fresh independent nonauthor, no descendants. This is an independently reconstructed scoped audit, not a verification-service response or a root claim promotion.
Terminal verdict: CHECKPOINT.
Service status: NOT_SUBMITTED.
Formalization status: NOT_FORMALIZED.

## 1. Findings and exact scope

**A: correct scoped argument.** I found no false or unsupported carrying implication in the proof that equality of the coefficient-one, fixed original plane's complete complex farfield implies equality of z, f, a for the stated same-axis prolate class, f>0 and a>1. I independently checked the actual forward problem, all angular orders, the focal L2 density and its full support, the fixed-body DtN estimate, the endpoint limit, the translation phase, and the final confocal incoming-wave contradiction.

**B: correct scoped carrying argument, with noncarrying corrections identified below.** I found no gap in the existence proof for exact, nonspherical radial shell geometry and an actual complex member of its full Dirichlet eigenspace with the same positive-definite M on both material walls. The rank-two perturbation is an exact invariant-axisymmetric spectral construction, not a truncation of the full spatial eigenspace. The first variation, normal orientations, strict sign choice and higher-order remainder support the conclusion. It supplies no original-plane Cauchy matching.

One auxiliary sentence is literally false without a missing qualifier, and an ancillary general round-shell assertion is not established by the supplied proof. Neither is needed in that unrestricted form for A or B. I do not silently rewrite the frozen packet or accept a reviewer-authored replacement. The lead should make any correction and freeze its bytes separately.

No counterexample to either declared theorem was found. No carrying repair is proposed in this report. Worldwide novelty, general SC/CB uniqueness, and existence of an original-plane matched pair are not established.

First open arrow: **current frozen packet -> lead-authored, separately byte-bound resolution of the noncarrying scope/notation corrections in Section 5.** This is the review closeout arrow, not an assertion that a new mathematical obstruction was found. Service authorization/acceptance and root adjudication remain separate later gates.

## 2. Read boundary and byte identity

I read all NINE .md files, BINDING.json and SOURCE_BINDINGS.json in review_packet002 completely before forming these findings. All ten entries listed by BINDING.json match both their recorded length and SHA-256. BINDING.json itself has separately recorded SHA-256:

e1e9e473c8d46ab6337316098216048f8f5399ecc4057aab81b870b07cf76e7c

BYTE_BINDINGS_INITIAL.json records every expected/actual byte count and digest, including all eleven packet files. The final freeze records a second read-only hash check. The older eight-file count did not restrict this review.

I did not open the optional historical C097 file, any author report, any other review directory, any root notes, any old/current verifier report, or any conversation outside this assigned thread. SOURCE_BINDINGS.json's original-source digests are provenance assertions: I verified that file's own bytes, not the unvisited original files. Permitted packet text does expose author/source labels and the stated nearest-prior descriptions. It does not supply a prior correctness verdict, and none was used as a premise. READ_EXPOSURE.md gives the full inventory.

## 3. Independent reconstruction of A

### A1. The actual problem, normalizations, and complete angular space

The change y=k O^T x sends the fixed incident exp(ik d.x) to exp(i y3), with no adjustable coefficient. For fixed f,a the prolate chart has rho=f sqrt((xi^2-1)(1-eta^2)), y3=f xi eta. Its metric gives precisely equation (2.1). Rotational invariance of the material AND the incident, together with uniqueness, puts the actual solution in the axial subspace. This eliminates no modes of that physical problem.

A_f=-((1-eta^2)S')'+f^2 eta^2 S on the regular spherical domain is a bounded nonnegative perturbation of the axial Legendre operator. Compact resolvent and min-max give n(n+1)<=lambda_n<=n(n+1)+f^2, with a complete orthonormal real basis. The endpoint flux condition excludes logarithmic angular solutions. A regular solution with both endpoint value and regular flux zero is locally zero by the integral equation and then globally zero. The angular Wronskian proves simplicity within this axial Sturm-Liouville problem. In particular neither S_n(1) nor S_n(-1) vanishes. This is unrelated to simplicity of a spatial shell eigenvalue.

The forward H1/2->H-1/2 DtN bound in Section 1 is a legitimate fixed-smooth-body bound. The complete outgoing spherical DtN gives the stated Fredholm problem; outgoing uniqueness gives its inverse and weak conormal continuity. No norm uniform in f,a or a degenerating geometry is required. The original total field retains (partial_r-Lambda_out)p on an enclosing sphere; only the scattered field is outgoing.

### A2. Radial solutions and the actual plane's incoming part

The separated radial equation is ((xi^2-1)u')'+(f^2 xi^2-lambda_n)u=0. The regular P_n is normalized by P_n(1)=1. With Z=sqrt(xi^2-1)H_n its potential is exactly the integrable Q_n displayed in Section 3, so the Volterra construction gives an outgoing branch normalized by exp(if xi)/xi. Its conserved flux is f, hence H_n has no real zero. The regular/logarithmic expansion at xi=1 has nonzero B_n, since a regular outgoing solution would have zero flux there. The Wronskian gives

2B_n=(a^2-1)(P_n(a)H_n'(a)-P_n'(a)H_n(a)).

Projection of the actual plane gives I_n(xi)=integral exp(if xi eta)S_n(eta)deta. It solves the same equation and is regular at 1, so I_n=I_n(1)P_n. The two endpoint terms in integration by parts are both present:

I_n(xi)=[S_n(1)exp(if xi)-S_n(-1)exp(-if xi)]/(if xi)+O(xi^-2).

The incoming coefficient is nonzero for every n. It is not a freely assigned shell coefficient. Projecting the existing physical scattered field yields -(I_n(a)/H_n(a))H_n on its OWN exterior. This uses no physical extension through material.

### A3. Arbitrary-exponential density coefficients

I checked the order of choices in Section 4. On [1,a], the regular integral equation in arcosh xi bounds P_n(a),P_n'(a) by a polynomial times exp(C_a n). For any fixed X>a, sufficiently large n satisfy lambda_n-f^2 X^2>=m(m+1), m=floor(n/2). The positive Volterra comparison then gives

P_n(X)>=Legendre_m(X)>=(1/3)(X+sqrt(X^2-1)/2)^m.

This uses the subinterval 0<=theta<=pi/3 in the positive Legendre integral. Since |I_n(X)|<=sqrt(2), the resulting bound for I_n(a) has arbitrary exponential decay: choose X for the desired rate FIRST, then its finite lower threshold for n. There is no uniform-in-X estimate being assumed.

For the outgoing separated field with boundary trace S_n, the material normal derivative is h_xi^-1(H_n'/H_n)S_n. Multiplication by the fixed smooth positive metric factor and pullback preserve the stated Sobolev spaces. The L2 normalization and H1 bound give ||S_n||_H1/2=O((1+n)^1/2), while dual self-pairing gives the matching inverse lower bound in H-1/2. Applying the actual fixed-body DtN bound yields |H_n'(a)/H_n(a)|=O(1+n). The Wronskian then bounds B_n/H_n(a) by a polynomial times exp(C_a n). Consequently d_n=B_n I_n(a)/H_n(a) decays faster than every fixed exponential. All constants may depend on f,a and on the requested rate.

### A4. Endpoint-safe exact line-source realization

The density h(f eta)=sum d_n S_n(eta) is in L2(-f,f). The supplied ENDPOINT_DETAIL_A is sufficient to make it Lipschitz on the closed interval: integrating the angular equation from the nearer endpoint bounds |S_n'| by (lambda_n+f^2)||S_n||_infinity. The eigenfunction supremum is polynomial in n. Thus both density and derivative series converge uniformly. No analyticity at either endpoint is needed.

For the explicit outgoing kernel without a 1/(4pi) factor,

w_h(x)=integral_-f^f h(t) exp(i|x-te3|)/|x-te3| dt,

the exact Newton integral is log((xi+1)/(xi-1)), including both pole limits. For each fixed interior eta, replace h(t) by h(z); the Lipschitz error is bounded, and replacing exp(iR) by 1 also has bounded error. Therefore w_h/log(xi-1) tends to -h(f eta). The Newton integral gives an endpoint-uniform majorant for this quotient, so dominated convergence is valid in each fixed angular projection. There is no exchange of an uncontrolled infinite modal sum at a singular endpoint.

The outgoing projected coefficient is c_n H_n, and the logarithmic coefficient comparison gives c_n B_n=-d_n. Every B_n is nonzero. Hence the full boundary coefficients agree with -p. Completeness followed by the smoothness of this explicit source field on the entire wall gives exact pointwise/trace equality there. Exterior uniqueness then identifies w_h with the actual scattered field on that body's own exterior. All modes, not a finite source approximation, enter this step.

### A5. Analyticity, full support, and center/focal-length recovery

On any compact complex neighborhood inside (-1,1), the scaled angular first-order system for (S_n,S_n'/(1+n)) has coefficients O(1+n), with polynomially bounded initial data. Its exponential-in-n holomorphic growth is dominated by the arbitrary-exponential d_n bound. Normal convergence proves analyticity of h on the open focal interval.

If h were zero, the scattered field would vanish, contradicting the zero wall for the everywhere nonzero original plane. A nonzero analytic density cannot vanish on an open subinterval. Thus the essential support of its zero extension is the entire closed focal segment, whether or not endpoint values vanish.

Translation by z0 e3 multiplies the incident-centered response by exp(i z0); the density becomes exp(i z0)h_0(t-z0). The farfield convention in the packet is consistent with the explicit kernel:

F(omega)=integral h(t)exp(-i omega3 t)dt.

Equality on all real observation directions already gives equality of these entire Fourier functions on [-1,1], hence everywhere. Compact-support moment uniqueness (or Fourier injectivity) identifies the L2 densities and therefore their supports. Endpoints determine z and f, without a phase-modulo-2pi ambiguity. No field is evaluated as a physical field inside its opponent's solid. Changing an overall 4pi farfield convention does not change equality.

### A6. Remaining confocal size and scope

Once z,f coincide, the explicit source fields coincide off their common segment. If a<b, their common total field has both complete zero traces. For any n with lambda_n>f^2 b^2, the radial energy identity on [a,b] has two positive coefficients and forces its projection to vanish. ODE uniqueness extends that zero radial solution. Its nonzero incoming plane coefficient cannot be canceled by an outgoing multiple of H_n. This contradiction gives a=b.

The conclusion is confined to the stated same-axis prolate class with the same coefficient-one incident plane. Spheres f=0, arbitrary axes, nonspheroidal second walls and general radial/SC/CB conclusions are not obtained. There is no stability bound implicit in Fourier analytic continuation.

First unproved carrying line in A: none identified.

## 4. Independent reconstruction of B

### B1. Actual physical necessary sign and true shell transfer

For physical U=exp(iz)+s, W_j=(partial_j-i delta_j3)U annihilates the incident and is outgoing. On a zero wall, grad U=nu q and Delta U=0 there imply

W_j=nu_j q,
partial_nu W_j=(grad_Gamma q)_j-H nu_j q-i delta_j3 q.

The tangential component of Hess(U)nu is grad_Gamma q; differentiating nu introduces no extra term because grad U is normal. Imaginary exterior Green flux therefore gives the claimed positive radiation matrix, with the minus sign in -Sym(F tensor e3). The outgoing convention produces farfield i(omega_j-delta_j3)F_far. A nonzero farfield is nonzero on an open patch; a nonzero real v cannot make v.(omega-e3) vanish on that entire patch. This proves strict positive definiteness for actual plane data, not a converse.

For an actual complex shell eigenfunction the real Helmholtz stress tensor has zero divergence, and its zero-wall traction is |q|^2 nu/2. The shell's inner normal is -nu_A, yielding F_B=F_A with the material-normal convention used in the packet. Green flux of partial_e v, with the same inner-normal reversal, gives C_B=C_A. Thus M_B=M_A for the full shell PDE, independent of a modal representation. These identities do not assign either normal to the physical q_i[p].

### B2. Exact seed and all-degree exclusion

The seed has ab=T, b-a=2pi and 2T^2+15T+75=20pi^2. The bounds follow from 3<pi<22/7; in particular

b < 22/7 + sqrt((22/7)^2+5) = 7,

while a=T/b<5/6 and b>6. This spells out the short upper-bound step in the seed file.

I reproduced the polynomial recurrence modulo r^2-s_*r+p_* and substituted s_*^2=(2p_*^2+35p_*+75)/5 using EXACT rational arithmetic. Every displayed Q_0,...,Q_6 agrees. The positive part of Q_6 is bounded by 1912470 p_*^2<3206385 p_*^2 for 0<p_*<5. The signs therefore exclude degrees 1,2,4,5,6. For EVERY l>=7 the radial energy has l(l+1)-r^2>0 because b<7, excluding every further mode. This is a complete spectral argument, not a finite scan.

At each fixed l, the solution vanishing at a is one-dimensional and phi_l'(a)=-a^-2. Thus the full spatial eigenvalue-1 space has dimension 1+7=8, while its invariant axial subspace has dimension 2. The outgoing spherical combination intended by H_l is j_l+i y_l (the packet should state this explicitly). Its Wronskian and the proportional Bessel vectors give the recorded real E_3 and beta=-1/(b^2 E_3)>0; alpha=-(ab)^-1 and gamma=-a^-2.

For the exact round seed, F is in fact zero for every member of its full eight-dimensional eigenspace: the degree-0 and degree-3 square terms have even parity, and the cross term is degree 3, orthogonal to each coordinate's degree-1 factor. Thus trace M=-F_z=0 at that seed, so positive definiteness is impossible there. This verifies the seed-to-deformed-sign comparison without appealing to any earlier verdict. It does not establish a theorem about every other concentric shell.

### B3. Exact spectral persistence, including mass and energy

The two radial graphs are actual boundaries. For small parameters their separation stays positive. An axial radial interpolation F_t maps the fixed shell to them. The standard precise meaning of the pulled-back Dirichlet operator in PROOF_B is the pair of forms

a_t(u,v)=integral J_t (DF_t^-T grad u).(DF_t^-T grad v),
m_t(u,v)=integral J_t u v,

with fixed H01 form domain. Equivalently, conjugate by J_t^-1/2 to use fixed L2 mass. Both the energy and the mass change; freezing the latter without this conjugation would give the wrong operator. I read the packet's phrase "their Dirichlet Laplacian" as this actual operator, not a mass-omitted surrogate.

Smooth small diffeomorphisms give analytic uniformly elliptic forms and compact resolvent. The isolated axial eigenvalue at the seed permits one contour excluding all other axial eigenvalues. Analytic resolvent transport and positive Gram normalization yield the real analytic rank-two projection and real symmetric matrix K. The full eight-dimensional spatial cluster need not stay dimension eight. Every axial eigenfunction obtained here still satisfies the full spatial PDE because the actual domain is invariant under axial rotations.

At the scalar seed, frame derivatives do not alter K': the commutator with the identity is zero. The Hadamard boundary matrix uses the shell normal, with reversed sign at the inner wall. Along sigma the l=0 second radial eigenvalue stays 1 because b-a=2pi, while the l=3 radial derivative is the strictly negative weighted integral displayed in the packet. Thus the diagonal-difference derivative is nonzero; its sigma off-diagonal is zero.

The eta variation contributes -b^2 alpha beta integral P3^2 divided by the fixed normalizing norms in the off-diagonal, a nonzero number. Its diagonal derivatives vanish by parity. The epsilon matrix is zero because integrals P1, P1 P3^2 and P1 P3 all vanish. These angular identities were checked exactly. The two-by-two constraint Jacobian in sigma,eta is nonsingular.

Real analytic implicit-function theory therefore applies to exact K, giving sigma'(0)=eta'(0)=0 and lambda(epsilon)=1+O(epsilon^2). Scaling both actual domains by sqrt(lambda) makes the eigenvalue exactly 1. That scaling is stationary to first order. This is an existence proof for a true family, not approximate eigenvalue tuning.

### B4. Source-independent eigenfield gauge and actual boundary derivatives

The gauge in Section 2 is available. Differentiating the actual L2 inner products of real normalized eigenfields produces no moving-boundary term because both traces vanish. The projections of their Eulerian derivatives onto the initial eigenspace consequently form a skew matrix. A real analytic basis rotation removes its off-diagonal part; the diagonal projections are already zero by normalization. Fixed real rescalings recover the displayed unnormalized phi choices. This construction has no dependence on the original source.

Since lambda'=sigma'=eta'=0, the Eulerian first derivatives solve the actual seed Helmholtz equation. Inner boundary motion gives u1(a)=-gamma P1 and v1(a)=-gamma P1 P3; the outer first-order traces vanish. The product is exactly (3/7)P2+(4/7)P4. These three forcing degrees are nonresonant. No unaccounted homogeneous resonant part remains after the chosen gauge.

For the radial solution R_l with R_l(a)=1,R_l(b)=0, constancy of r^2(phi_l R_l'-phi_l' R_l) gives 1 at a and b^2 phi_l(b)R_l'(b) at b. Hence t_l=1/(b^2 phi_l(b)), with its stated sign. This checks the Cauchy coefficient, not just a trace relation.

The scaled outer wall is stationary to first order. Its normal, area form and radius therefore have zero first variation. The actual outer normal derivatives are exactly

q_u=alpha+epsilon(-gamma t1)P1+O_C1(epsilon^2),
q_v=beta P3+epsilon[-(3/7)gamma t2 P2-(4/7)gamma t4 P4]+O_C1(epsilon^2).

Parameter-analytic elliptic regularity on the fixed smooth shell supplies these genuine C1 Taylor remainders. Only the first derivative has finite angular support; the exact perturbed fields retain all their higher modes. After fixing tau, the tensor integrals, normals and measures have O(epsilon^2) remainders as well. No numerical estimate of a uniform radius is needed for this existential theorem.

### B5. Strict signs and geometry

For axial q at the stationary round outer wall,

c=-pi b integral mu(1-mu^2) Im(conj(q)q_mu),
F_z=2pi b^2 integral mu |q|^2.

The checked angular integrals are 4/7,4/5,0 for the three current terms, and 6/35,8/63 for the degree-3 pressure cross terms. Substitution gives precisely

c'_(q_u+i q_v)(0)=(4pi b/7)gamma[beta t1+(3/5)alpha t2]=-K<0.

Here t1,t2>0, t1/t2=(9+3ab)/(ab)>3, and beta/|alpha|>1 by the seed bounds. The strict sign is exact. For q_u alone F_z'=-P with P=(8pi b^2/3)alpha gamma t1>0. The derivative R for q_v is finite and determined; leaving it symbolic is legitimate because no sign of R is required.

For the actual eigenfield u_epsilon-i tau v_epsilon^(real), realness of the two fields gives

c=tau K epsilon+O(epsilon^2),
F_z=(-P+tau^2 R)epsilon+O(epsilon^2).

Fix tau>0 so 2tau K+tau^2|R|<P, then take epsilon>0 sufficiently small. Both transverse entries c and the axial entry -2c-F_z are strictly positive. The order of choices is correct. True shell transfer gives the identical tensor on the inner wall, with its actual material normal.

The positive radial graphs give strictly nested ball-like materials with connected boundaries and exteriors. The inner graph contains a genuine nonzero dipole radial term, so the family is nonspherical; it is not assumed that BOTH individual walls have been proved nonspherical. Nothing in the theorem requires eta(epsilon) to be nonzero. The construction imposes axial symmetry but no common equatorial reflection. Its actual first-order pressure F_z=-P epsilon+O(epsilon^2) for the real seed continuation also distinguishes the deformed construction from the round-seed parity cancellation.

B changes the proposed UNIVERSAL sign-only obstruction: there exists an actual shell eigenfield satisfying this necessary sign on both walls. The freely selected tau is allowed in that existential shell statement. It would be invalid to select tau as though it prescribed physical q_B[p]; the packet explicitly does not do so. The still-missing physical arrow is equality of the complete outer Cauchy normal with that of the fixed original plane, not another finite sign calculation.

First unproved carrying line in B: none identified at the declared shell-sign scope.

## 5. Required corrections, clarifications, and unsupported extrapolations

1. **Literal overstatement, noncarrying:** DEFINITIONS_AND_INTERFACES_B.md:11 says that for an axial wall C=diag(c,c,-2c) and F is axial. The wall alone does not imply this; q must also be invariant under those rotations. On a sphere of radius b, the smooth real q=1+omega_1 has C=0 but F=(8pi b^2/3)e1, which is not axial about e3. Required lead correction: qualify the symmetry assertion and the one-variable round formulas by an axisymmetric q. All B fields to which those formulas are actually applied are axisymmetric, so this counterexample does not refute B.

2. **Unproved ancillary generalization:** PROOF_B.md:133, "Round shells fail the sign," is broader than the complete round seed analyzed in the packet if read as quantifying over all concentric shells. I reconstructed failure for the supplied full eight-dimensional seed above. No general all-concentric-shell proof is supplied or needed. Required lead correction: restrict this remark to the supplied seed, or separately supply and freeze the broader argument. I make no claim that the broader statement is false.

3. **Notation clarification:** EXACT_SEED_B.md:29-39 uses H_l and M0 without defining them locally. State H_l=j_l+i y_l. The outgoing round propagation E0 is described sufficiently to infer its multipliers; M0 in the unused plane-residual display is not specified as an operator in this packet. Define it explicitly or remove that unused display from the declared dependencies. This omission does not affect the eigenvalue, t_l, beta or tensor proof used by B. I have not promoted an unspecified M0 identity to a physical matching premise.

4. **Operator presentation clarification, not a newly repaired carrying gap:** PROOF_B.md:49 should explicitly record the mass form/conjugation summarized in B3. The phrase "Dirichlet Laplacian" mathematically determines it, and the stated exact spectral construction is valid with that actual operator. No conclusion survives replacing it by a fixed-mass energy-only approximation. The lead can make the already intended operator definition explicit.

5. **Packet navigation:** DEPENDENCY_SCOPE.md:3 has the stale seven/eight-file count; the actual count is nine .md files. DEPENDENCIES_AND_DELTA_A.md:3 names nonexistent PROOF.md, and PROOF_A.md:216 points to the wrapper STATEMENT.md rather than the exact STATEMENT_A.md. Correct these references when refreezing. My actual full read followed BINDING.json and the current review charter.

6. **Limits on interpretation:** PROOF_B.md:135 is a valid warning that this sign test has not supplied the physical Cauchy identification. It is not a proved impossibility theorem about every conceivable collection of future positivity identities. Likewise no historical or worldwide novelty statement follows from a source label, a missing keyword, or these local computations.

There is no reported critical gap in either declared theorem. Items 1 and 2 prevent me from calling every auxiliary sentence in the packet correct without qualification. They are disclosed, not silently fixed.

## 6. Nearest-prior/delta audit and remaining dependencies

A's reconstructed old confocal mechanism takes equal center and focus as hypotheses and then excludes different sizes by a high-degree energy/incoming-tail contradiction. A's additional focal-source realization, analytic full support and Fourier identification remove those hypotheses within the same-axis prolate class. This is a substantive mathematical enlargement of that reconstructed predecessor's scope. I did not inspect the historical corpus, so this comparison does not establish that the historical file or worldwide literature lacked another route.

B reuses the exact resonant round shell and its complete 0/3 spectrum. Its additional mechanism is exact analytic persistence under a dipole inner-wall perturbation with two shape parameters, followed by a source-independent complex eigenfield choice producing a positive actual tensor. This is more than the Cauchy relation or spectral retuning alone: the normal response and strict sign are computed. It is still only sign compatibility, and supplies no new matched pair.

Dependencies used in this reconstruction are the equations and exact algebra in the nine packet files, plus the explicitly stated standard smooth-domain elliptic/trace theory, compact spectral perturbation and real analytic implicit-function theorem. No old dynamic inverse/cost estimate, numerical certificate, model consensus, peer result or verifier verdict was used. No external paper was imported.

## 7. Reproducibility, actual requests, and freeze

Exact checks use the radial polynomial recurrence only through degree 6, with a proof for every higher degree, and finitely many rational Legendre polynomial integrals. They are saved as exact_identity_checks.py and exact_identity_checks.js. Their actual outputs are retained; both exact rational implementations pass all displayed identities. This is an algebra check, not a numeric scattering certificate.

The initial unqualified python invocation returned exit_code=1 with empty tool output and produced no captured output file; no mathematical success is attributed to it. The JavaScript rational check then executed successfully in the existing tool runtime. A later user message supplied an installed Python executable only. That exact executable ran the saved Python script successfully with exit_code=0; its request metadata and output are retained. No install, configuration/PATH change or model test occurred.

READ_EXPOSURE.md, REQUEST_LOG.json and BYTE_BINDINGS_INITIAL.json are part of this review evidence. FIRST_REPORT_FREEZE.json binds this FIRST_REPORT and the evidence hashes after a final packet-hash comparison. CHECKSUMS.sha256 binds the produced local review artifacts except itself. I will not edit FIRST_REPORT.md after that freeze; any later correction would require a distinct addendum and new binding.

No memory, theorem-search, agent-launch, service, Goal, Git, GitHub, account or database call was made. Known approval denials were not retried or bypassed. No private proof was publicly uploaded. The review is complete within its assigned role; later author changes do not inherit this byte-bound finding.

