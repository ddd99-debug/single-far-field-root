# Independent verification result

Run: 20260917T182914Z_c0932f821a64

Terminal verdict: **PROVED**, exclusively for the submitted scoped clauses (A)-(F).

RH_MODE = AUDIT_RH. History visibility: current submission, current verification instructions and records, and checked primary reference. Two bounded independent reviewers supplemented the root sequential audit; reviewer agreement was not used as proof.

## Statement and hypotheses

The exact submission remains in [prompt.md](prompt.md). It fixes the original positive wavenumber, direction and coefficient-one incident plane, smooth bounded one-sided obstacles A and O with connected exteriors, nonempty O and compact containment of closure(A) in O, permitting empty A. Clauses (A)-(E) use a common nonresonant enclosing radius selected by the proof. Clause (F) permits any enclosing radius and conditions the observation estimate and vanishing-residual collapse on Z={0}, for the full cavity eigenspace and the entire target boundary.

## Verification summary

The full proof was checked in textual order, from the outgoing foundation through P sections 1-8 and R1-R5. No critical errors or gaps were found. For (A)-(E), strict eigenvalue monotonicity justifies the common nonresonant radius; the analytic-shell geometry, connected positive-aperture exteriors, zero-extension spaces and their Mosco limit are valid. The coercive-plus-compact argument proves strong H1 convergence of the actual fixed-plane fields. Fixed-collar regularity and Green representation justify the whole-Sigma and complete far-field conclusions. Distributional source signs and H^-1 convergence are correct. The concentric finite-harmonic argument proves the stated nonattainment. For (F), normalization of a hypothetical unbounded actual sequence produces a limiting cavity eigenfield with zero whole-Sigma trace. Under Z={0}, compactness and coercivity contradict its unit norm. The resulting bound, strong convergence for vanishing-J sequences, retained-mass contrapositive, and ground-state trace injectivity all follow with the stated quantifiers. The required arXiv theorem search was followed by primary-source verification of [Lemma 2.5 and its definitions](https://link.springer.com/article/10.1007/s00211-021-01182-y), whose assumptions match the nonresonant application. Acceptance is limited to the submitted scoped theorem (A)-(F); it establishes neither an exact original counterpair nor full-class uniqueness or an admissible distinct limit pair.

Critical errors: 0. Gaps: 0. No repair is required for the scoped statement.

## Sequential proof checks

### Input statement and hypotheses

- The full submitted markdown is usable proof text. The target is precisely scoped to shielding (A)-(E) and conditional resonant estimate (F).
- A may be empty; O is nonempty; both have smooth one-sided compact boundary and connected exteriors; compact containment yields a nonempty open shell and fixed collars.
- Nonresonance is an existential radius selection in (A)-(E), explicitly absent in (F). The latter instead assumes injectivity of the complete Sigma trace on the full k² eigenspace where invoked.
- No endpoint with connected exterior, exact original counterpair, nonround nonattainment, or arbitrary-load uniform inverse at resonance is part of the conclusion.

### Foundation F, section 2: fixed-domain trace, compactness and reference form

- Finite smooth-chart extensions establish the trace bound and compact H1-to-L2 embedding on each fixed domain; no moving-domain constant is used.
- Connectedness of the truncated exterior follows by rerouting excursions through the obstacle-free collar.
- The contradiction proof of coercivity uses a normalized H1 sequence, strong L2 compactness, a weak H1 limit with zero gradient, and its vanishing outer trace; hence the constant limit is zero. The trace upper bound gives the reverse norm inequality.

### Foundation F, section 2: outgoing radial formulas and DtN

- The displayed inverse-power expansion gives h0=-i exp(iz)/z and h1=-exp(iz)(1+i/z)/z and has the stated general B_l factorization.
- For m<=l, the product defect is bounded by sum h/(2l-h)<=m(m-1)/(2l); the omitted exponential tail for m>l is also controlled by m²/l. Uniform compact-disk summation and Cauchy estimates give B_l=exp(-iz)+O(1/l), including derivatives.
- Since exp(-iz) has no zeros on a compact disk, the large-l ratios are well-defined there; Wronskians ensure nonzero real low-mode denominators and a common complex neighborhood for finitely many low modes.
- The DtN correction has multipliers O(1/l); its H1/2-to-H-1/2 tail norm is O(l^-2). Thus the fixed form is a bounded analytic compact perturbation of the reference form.

### Foundation F, section 2: uniqueness, actual forcing, regularity and far field

- Im T_k,l=1/(kR²|h_l(kR)|²)>0 has the correct sign. The homogeneous Green identity forces every outer trace coefficient to vanish, outgoing extension vanishes, and connected-exterior unique continuation eliminates the solution.
- Compact perturbations of a coercive isomorphism have index zero; therefore uniqueness implies invertibility. The local inverse Neumann series proves analytic dependence near k.
- The load partial_r p_lambda-T_lambda p_lambda imposes precisely the outgoing condition on U_lambda-p_lambda with the fixed whole inner Dirichlet condition.
- Fixed smooth-boundary regularity, local Sobolev bootstrapping and factorial decay of reciprocal Hankel factors justify smooth far fields and their analytic parameter dependence. Vanishing full far field eliminates every outgoing harmonic coefficient and yields the stated Rellich implication.

### P section 1: cavity connectedness and common nonresonant radius

- Connected exteriors and strict enclosure of the whole obstacle let every cavity point reach an obstacle-free collar inside B_R. Thus Omega_X(R) is connected for X=A,O, including empty A.
- The compact positive inverse of the Dirichlet energy yields a complete discrete eigenbasis and the Rayleigh min-max formula.
- For R2>R1, zero extension of the first j eigenfunctions is a legitimate j-dimensional H0^1 subspace. If the jth eigenvalues were equal, orthogonality to all lower eigenfunctions in the larger domain forces a nonzero member to be an eigenfunction there, vanishing on the outer annulus. Unique continuation contradicts this.
- Every eigenvalue index therefore excludes at most one radius. The union of excluded radii for both obstacles is countable, so a common admissible nonresonant R exists without an extra hypothesis on A or O.

### P section 2: analytic common shell and positive-aperture exterior topology

- F>epsilon² implies g>epsilon²/2, giving closure compactly inside R<r<L and positive separation from O.
- The only positive critical value of F is Delta²/2 at r=(R+L)/2, direction -d. The imposed epsilon²<Delta²/16 avoids it, so the complete boundary is a regular analytic compact surface.
- Meridian paths toward -d and the connected interval g(r)>epsilon²/2 join every point of C_epsilon. Complement meridian paths toward +d and the free axis connect the cavity with the unbounded exterior.
- Separated smooth boundaries make each union one-sided smooth. The backgrounds cancel from the set difference, and compact containment plus nonempty O ensures positive |O minus A|.
- Increasing C_epsilon fills the annulus except for a line. Density and compactness give Hausdorff convergence of closures for arbitrary epsilon->0. The limiting exterior has precisely the nonempty connected cavity and the outer unbounded component.

### P section 3: zero-extension spaces, Mosco convergence and splitting

- For each fixed smooth obstacle, zero trace is equivalent to H1 zero extension; the spaces defined by a.e. vanishing are closed.
- V0 is contained in every V_epsilon, so the recovery sequence is constant. Weak L2 testing on any fixed C_delta and on X proves membership of every weak subsequential limit in V0.
- The exceptional positive-axis segment has zero three-dimensional measure, which suffices for the stated volume-space definition. No capacity theorem or removal-of-sources assertion is needed.
- Fixed interface traces on S_R, S_L and boundary X give the exact direct sum of the H0^1 cavity space and the exterior annulus space with zero trace on S_L. Cross terms vanish; only the exterior block reaches S_T.

### P section 4: fixed form, uniform inverse and physical strong limit

- The reference form is coercive on the fixed full H1(B_T), independently of epsilon. The volume term and corrected outer DtN induce a compact H-to-H* perturbation.
- At positive epsilon, connected-exterior outgoing uniqueness gives invertibility. In V0 the selected nonresonance eliminates the cavity kernel and ball-scattering uniqueness eliminates the outer kernel; restricted Fredholm index zero then gives invertibility.
- An unbounded sequence of restricted inverse norms yields normalized vectors with vanishing restricted residuals. Weak membership and constant recovery force the weak limit into the limit kernel, hence zero. Compactness and testing on the same vectors contradict coercivity.
- Uniform boundedness gives weak convergence for a fixed load. Since u0 belongs to every V_epsilon, testing with u_epsilon-u0 yields the energy identity in the proof; its RHS vanishes by weak convergence. Compactness then upgrades to strong H1 convergence.
- For f_p, the cavity load is zero and the outer block is exactly the coefficient-one plane forcing for B_L. This identifies u0=u_star without altering incident amplitude. The arguments apply to every fixed T>L and all epsilon->0.

### P section 5: whole Sigma traces, positive shell mass and full far fields

- Compact separation gives a fixed collar of the whole Sigma inside B_R minus closure A. Homogeneous Helmholtz regularity upgrades H1 convergence there to every fixed C^m norm.
- Strong L2 convergence proves M_epsilon->0. If any M_epsilon were zero, the actual field would vanish on a nonempty open subset of its connected physical exterior, contradicting the nondecaying plane wave plus outgoing O(1/r) scattered field.
- Outside B_L, fixed-collar elliptic estimates give smooth convergence of both Cauchy data. Green representation with the common p cancelled controls every fixed angular derivative of the full scattered far field.
- The ball far field cannot vanish, because Rellich would make its scattered field zero while the modulus-one incident plane would then violate the sound-soft boundary condition.
- The constructed nonnegative J values tending to zero prove the claimed infimum within bounded support, without asserting attainment.

### P section 6: distributional sources and inadmissible endpoint

- Green's second identity with exterior normal -nu_D gives the displayed positive sign for (Delta+k²)u=(partial_nu_D U) delta_boundaryD.
- The differential operator maps H1(B_T) boundedly into the dual of H0^1(B_T), so complete-source convergence is strong in precisely the asserted H^-1 topology.
- A vanishing limiting source would make u_star a homogeneous weak Helmholtz solution across S_L; its vanishing on the ball and unique continuation contradict its actual incident plane outside.
- On a fixed collar of each fixed X boundary, homogeneous Dirichlet elliptic estimates give smooth normal-derivative decay. Fixed surface trace bounds imply this contribution tends to zero in H^-1; subtraction gives convergence of the combined moving-wall source.
- The unfilled limiting solids have disconnected exteriors; filling bounded components gives the same ball for both. This supplies no distinct admissible endpoint.

### P section 7: concentric exclusion and nonattainment

- Equal far fields give equal actual total fields throughout the connected exterior of O union C by Rellich and unique continuation. Since the common background is outside O, the A-union-C field has whole zero traces at a and b.
- The spherical harmonic energy identity eliminates every l with l(l+1)>k²b². Each surviving zero-at-a radial mode is proportional to the displayed phi_l; the nonzero Wronskian prevents an additional radial freedom.
- The resulting finite sum V solves Helmholtz on R3 minus {0}. That set contains the whole exterior of A union C because a>0; connected-exterior unique continuation therefore propagates U=V to infinity even when C is nonradial.
- Every retained radial mode is O(1/r), contradicting U=p+O(1/r). The same contradiction starts directly from J=0, establishing strict positivity as well as unequal far fields. The argument is confined to the stated concentric walls.

### P section 8 and main scoped theorem: dependencies and scope

- The stated abstract Mosco theorem is corroborative: its required proof is independently present in P sections 3-4. Exact bibliographic and contextual checking is deferred to the required reference stage.
- No optional positive-amplitude forward reference, old verdict, resonance paper, or numerical claim is used as a mathematical premise.
- The repeated S(A)-(E) conclusion matches the original hypotheses and is supported by sections 1-7. The stronger full inverse at resonance and admissible-limit attainment remain expressly excluded.

### R1: exact resonant spaces and kernel

- The established geometry, fixed form, constant recovery and weak membership do not depend on nonresonance.
- The complete cavity eigenspace is finite dimensional. Zero Dirichlet traces give valid zero extensions in V0.
- The limiting kernel is exactly E in the cavity and zero in the outer block; ball-scattering uniqueness is unaffected by cavity resonance.
- A fixed smooth interior hypersurface has a bounded H1(B_T)-to-L2(Sigma) trace. Bounded linearity gives weak trace convergence; all components of Sigma are included.

### R2: trace observation bounds the actual unnormalized field when Z={0}

- The negation of the quantified small-epsilon estimate permits epsilon_n<1/n and N_n>n(1+trace_norm_n). Thus N_n tends to infinity and the normalized solutions have unit H1 norm and exact load f_p/N_n.
- Weak membership and testing against fixed V0 vectors place every selected weak limit in the limiting kernel E. The normalized complete Sigma traces tend strongly to zero, so the weak limit belongs to Z.
- Under Z={0}, the weak limit is zero. Testing with v_n gives a(v_n,v_n)->0; compactness separately gives K0(v_n,v_n)->0; coercivity contradicts unit norm.
- Only the actual fixed-plane loads are used. Normalization is internal to the contradiction argument and does not alter the asserted physical solutions. No resonant inverse is assumed.

### R3: actual vanishing-J sequences, strong convergence and retained-mass necessity

- R2 bounds each sequence for each fixed T when Z={0} and J_n->0.
- Every weak limit solves the exact V0 equation: its outer component is the actual B_L total field, while its cavity component lies in E. Vanishing full trace places that component in Z, so it is zero.
- The difference u_n-u_star belongs to V_epsilon_n because u_star belongs to V0, which is contained in every V_epsilon_n. The energy identity follows from the actual equation tested with this difference; u_star need not solve on V_epsilon_n.
- Weak convergence makes both RHS functionals vanish, and compactness plus coercivity gives strong H1 convergence. A subsequence contradiction gives the whole sequence, for every fixed T separately.
- Strong L2 convergence collapses the actual shell mass. Its contrapositive establishes that J_n->0 with limsup M_n>0 requires Z nonzero.
- Any nonzero element of Z has the stated three complete zero traces. Unique continuation prevents it from vanishing on the open shell, but the proof does not assert it is excited or realized as an actual limit.

### R4: lowest Dirichlet eigenspace and trace injectivity

- The carried Dirichlet Poincare estimate gives lambda_1>0. A real first eigenfunction and its absolute value have the same Rayleigh quotient; minimization gives the weak Euler-Lagrange equation and interior smoothness.
- On an interior ball, the harmonic extension of nonnegative boundary values and the positive Dirichlet Green potential of lambda_1 phi are nonnegative. An interior zero forces the latter integral to vanish, hence phi is zero on the ball, contradicting unique continuation.
- The absolute value of every real first eigenfunction is strictly positive; continuity and connectedness then make each real eigenfunction have one sign.
- A second independent real first eigenfunction could be combined to be orthogonal to a positive generator, impossible for a nonzero function of one sign. Complexification is therefore also generated by that positive real function.
- The whole Sigma is nonempty and compact inside the cavity. The positive generator has a positive minimum there, proving Z={0}.

### R5 and repeated full extended statement: dependency and quantifier reconciliation

- The resonant extension invokes the carried explicit proof, with no additional external resonance theorem.
- The consequence for J_n->0 is under Z={0}; the necessary condition for retained mass is its correctly stated contrapositive.
- The conclusion is for each fixed T, with geometry-dependent constants, not a bound uniform in T or arbitrary changing obstacles.
- All repetitions of the theorem preserve the same hypotheses and conclusions. No conclusion is claimed when Z is nonzero beyond the stated necessary condition.
- The first explicitly unresolved arrow lies outside the submitted scoped theorem: constructing an actual positive-aperture whole second zero wall with nonzero shell field. No such construction, full original uniqueness, or original counterpair has been inferred.

### Independent bounded review reconciliation

- foundation_review independently checked Foundation F section 2 and P section 7 and reported no critical error or substantive gap.
- resonant_review independently checked R1-R5 and clause (F) conditionally on the carried P dependencies and reported no critical error or substantive gap.
- Root independently checked those dependencies and the same assigned arguments; acceptance does not rest on reviewer agreement.

## External reference and exact applicability

The required theorem search was performed first and produced related, nonmatching results. The built-in web fallback then located the actual published article. Its Lemma 2.5, full proof and definitions in sections 2.1-2.3 were read and compared directly. The arXiv identifier, authors, journal volume, page range and DOI were confirmed. A search miss was not classified as a false reference.

The lemma concerns complex Hilbert spaces, closed linear subspaces with norm recovery and subsequential weak-limit membership, and continuous sesquilinear forms admitting a coercive part plus a compact part. Invertibility is that of the restricted variational operator. These definitions match the actual volume spaces and forms proved in P3-P4. There is no flat-screen condition in the abstract lemma. The resonant extension does not invoke its invertibility conclusion for a singular limit. [Primary source, Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y).

## Scope and first open arrow

First unproved or false line within the submitted theorem: none found.

Exactly one open arrow beyond the accepted scope: construct an actual positive-aperture whole second zero wall with nonzero shell field. Neither a nonzero element of Z nor the accepted limiting sequence proves this. No original full-class uniqueness or exact counterpair is certified, and no canonical claim state has been changed.

## Evidence and reproduction

Read prompt.md in its supplied order, then the statement_checks and reference_checks snapshots under audit_memory. Repeat the cited arXiv-first reference search and compare the primary definitions with P3-P4. Reconstruct the dependency graph in DEPENDENCY_GRAPH.mmd. verification.json is the validated, required machine-readable verdict. STATE_DELTA.json records the scope and absence of canonical edits. CHECKSUMS.sha256 covers the immutable submission, final artifacts and memory snapshots. The runtime-managed log.md continues to grow and is intentionally outside the immutable checksum set.

No mathematical computational claim or formal proof is made; no numerical certificate, executable mathematical source, build, installation or environment change is needed. Verification evidence consists of explicit mathematical deductions, the primary-source applicability check, and the preserved audit records.

All declared verification conditions have been met, including successful write_verification_output to results/20260917T182914Z_c0932f821a64/verification.json.
