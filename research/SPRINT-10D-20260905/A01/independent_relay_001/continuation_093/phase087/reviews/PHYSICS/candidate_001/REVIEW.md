# Independent nonauthor physics review of C093 candidate_001

Terminal verdict: **CHECKPOINT**.

Audit finding: **NO_ERROR_FOUND** in the complete frozen candidate after the reconstruction and hostile checks recorded below. This is a full-chain informal nonauthor review, with reproduction of the embedded directed certificates. It is not a native verifier return or a formal proof. The original problem remains **UNRESOLVED pending the required verification and root adjudication**; this reviewer does not promote it.

## 1. Exact object, exposure, and scope of the finding

This review is separate from the completed A1 diagnostic review. The same independent nonauthor context was reused as instructed. No other reviewer report was read. The complete C093 user attachment, boundary, and original problem had already been read for this role; this candidate was then read in full, including every embedded historical C/N/R/J/K argument, executable certificate, actual certificate output, and all new Modules II–V. Neither the old verdicts nor the A1 finding is a premise.

The reviewed files under `staged_continuation/continuation_093/candidate_001/` are:

| File | Bytes | SHA256 |
|---|---:|---|
| STATEMENT.md | 3402 | 1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d |
| PROOF.md | 241988 | 77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f |
| BINDING.json | 761 | 6f24da398654e91f4176ab341747609dbe066a8c3d1a407f32339eb444825aef |

Both mathematical hashes match the supplied binding. All 2,034 lines of the proof were read in bounded sequential chunks. The line references below address these exact frozen bytes.

Requested mathematical role: gpt-6-astra / ultra; effective hidden backend UNKNOWN. RH_MODE=RETHLAS_ONLY. No repairs were authored. No verifier, other agent, model session/CLI, Git/Goal action, installation, service change, or outside-workspace file inspection was used. The authorized existing Python executable was used solely to replay the embedded certificates. All new artifacts are inside this review directory.

## 2. Claim and exact endpoint under review

The candidate asserts an existential counterpair for the original coefficient-one plane at its fixed k,d. Its normalized construction selects an axisymmetric inner analytic solid A, a strictly larger separated analytic solid B, and the same finite union C of remote circular solid tori. The proposed pair is A union C and B union C. Its final scattered field is the single function

    s = w + S_C[p+w].

The counterpair conclusion requires every step of the chain below, not merely successful illumination or an auxiliary two-wall solution. The candidate's use of an axisymmetric subclass is legitimate for an existential alternative; it does not assert that arbitrary original obstacles reduce to that subclass.

## 3. Embedded base C and the directed evidence

### Algebra and physical base

The common radii obey b-a=2 pi and the stated quadratic in ab. Substitution in the l=3 sine/cosine formulas makes the radial determinant vanish. The auxiliary entire incidence plus the outgoing l=0,3 field gives U0 zero on both full spheres. The Wronskian yields gamma=-1/a^2 and the outer constants alpha and beta with the signs used in the subsequent real projection. The imaginary coefficient v=1/10 prevents either real-wall normal derivative from vanishing: a vanishing imaginary part first forces P3=0, leaving a nonzero real constant.

The outgoing propagation E_l=H_l(b)/H_l(a) is the physical spherical propagation, not an interior Dirichlet inverse. Its denominators have no positive-real zero. The full plane mismatch uses every Legendre coefficient. Expanding Im(B# E[(1+zeta P3)h]) reproduces the scalar matrix A, including both one-multiplication terms and the complete M e_i M term. Row zero is identically zero because alpha E0=beta E3=-1/b^2 and the resonant plane mismatches in degrees 0,3 vanish.

### Infinite tail and finite certificate

The shifted matrix's tail really includes the backward columns n-3,n-1. Their intermediate imaginary Hankel ratios are superfactorially small. The remaining forward terms have the stated geometric suppression. The finite core retains every column it can reach, and the l-infinity Neumann argument uses the analytic infinite tail as well as the interval matrix. The supported approximate solutions are used only through their complete residual and the proved infinite inverse; they are not substituted for the full field.

The first embedded Python block was extracted byte-for-byte into `CERT_MAIN.py` and executed in this review directory. It exited 0. Its actual `CERT.json` and stdout log reproduce the complete output, including:

- core-plus-tail preconditioned error bound 0.2881397071742038577... uniformly for u in [0.08,0.09];
- analytic tail row bound 0.0359649718060500103...;
- determinant interval strictly above 53366 at u=0.08 and strictly below -41182 at u=0.09;
- the stated global approximation-error enclosures.

The interval arithmetic implementation was also read. Pi uses outward conversion of exact alternating-series rational bounds; the sine/cosine and regular Bessel tails are explicit; finite elimination produces exact decimal approximants subsequently tested by directed residual calculations. The code does not infer invertibility from unvalidated floating-point pivots. The n>N+3 residual is correctly replaced by the monotone complete forcing bound because the least remaining column is n-3.

The full embedded radial definitions were replayed separately in `CERT_RESONANCES.py`, without following its historical provenance path. The five nonresonance intervals reproduced and excluded zero; the upper enclosure for b squared was 48.8320044139... . The l>=7 energy argument then excludes all remaining radial resonances. Thus the controls' degree-1 and degree-2 denominators are not guessed nonzero.

The weighted smoothness argument uses the superfactorial backward tail and proves full convergence of the outgoing series, including radiation. The complex-zero cancellation for the outer normal division uses the full identity B#F=BF# and the absence of common zeros, rather than division through an unchecked zero.

## 4. N: actual outgoing propagation and the exact analytic norms

The variational construction retains the physical outgoing DtN on the outer sphere. Its imaginary multipliers are positive and its difference from the positive comparison form is compact. The kernel argument uses both Cauchy data at the enclosing sphere, so no shell eigenvalue restriction is inserted. Small complex embeddings are analytic parameter devices; physical identification is made only for real embeddings.

The conormal sign in (4), line 1061, is correct: the truncated fluid annulus has the opposite normal at its inner boundary. On real embeddings the reference conormal is the physical normal derivative multiplied by the physical surface Jacobian. The construction attaches the exterior outgoing solution with both traces matching and produces no artificial interface source.

The complex-rotation calculation retains the quarter-order factor. The squared norm of the rotated zonal harmonic is P_l(cosh(2 tau)), comparable to exp(2 tau l)/(l+1)^(1/2). Consequently the H^(1/2) to H^(-1/2) estimate becomes exactly A_tau^(1/4) to A_tau^(-3/4). No half-power conversion was omitted. The estimates are first obtained on polynomial data and then extended by density; they do not assume analytic output before proving it.

I checked the conformal-axisymmetric equation directly. Starting from the axisymmetric three-dimensional Laplacian, v=sqrt(Y)u produces the potential 1/(4Y^2). After the conformal pullback and the regular gauge y=exp(s/2)sqrt(M)u, the angular operator is the zonal spherical operator, giving (N+1/2)^2 and the stated K. The apparent pole term cancels at both axes; its limit is -r^2 S(Phi)/6. The final gauge is regular and nonzero, unlike the intermediate sqrt(Y). Thus a flat two-dimensional angular equation is not substituted for the original PDE.

The surface measure and normal factors give exactly the outer operator

    1/2 + M_s/(2M) + M^(-1/2) Lambda_X M^(-1/2).

The radial Wronskian is H_l(ka)/(kb), the Green kernel has derivative jump +1, and its negative boundary lift has outer Robin trace +1. The increasing angular width w(s) cancels the forward radial exponential exactly; in the opposite direction there remains a decaying factor. The boundary lift loses one polynomial order, precisely balanced by the perturbed exterior DtN. These estimates support the full norm-small Neumann equation and the normalized transfer isomorphism. Low outgoing modes are retained instead of being replaced by a harmonic high-frequency boundary condition.

## 5. R/J/K and the local-input extension

### Real projection and geometry

The real-linear maps R,S obey f=Rf+zeta Sf. At the base, R c_b=alpha is nonzero; its perturbation can therefore be inverted on the controlled complex ellipse even when c_b itself has complex zeros. The actual projected derivative is a small perturbation of the full base inverse after the Q-dependent exponential normalization. The conversion from unnormalized Legendre coefficients to the Hilbert norm includes the half-power change. Its tail is bounded in l2 by the stated row/column Schur estimate, while its finite head is controlled by the independently proved l-infinity inverse. This is not an automatic or unjustified identification of the two norms.

The normal-graph shape derivative retains the true outgoing response and the outer evaluation term. Solving its nonconstant real projection leaves exactly one scalar multiple of zeta. The actual shell flux eliminates that scalar to quadratic order because its coefficient is -4 pi b^2 v alpha, bounded away from zero. The inner wall's zero *value*, not a vanished normal density, removes its flux contribution.

The conformal correction formula has the two independent normal velocities and the real modulus change. Its outer tangential residual term is retained and is quadratic in the current residual. I used the expressly corrected derivative domain H-3 delta in J, line 1392, repeated in K. I did not use the earlier displayed H-2 delta twelve-derivative estimate. At the poles I used K's fixed-disk argument, not an unsupported assertion about raw mu derivatives at their branch points.

### Uniform analytic iteration

The strengthened terminal-weight estimates are supported by differentiating rotation covariance and retaining the derivative-weight comparison. Four extra angular orders give the actual normals the rotated H^(7/2) bound required for C2 multiplier control. Twelve map derivatives cover the stated finite orders. The exact outgoing Green construction is then valid at these higher polynomial weights; no progressively shrinking unrecorded margin multiplies the fixed initial deformation.

The complex-Q extension uses a fixed branch of log Q, controls all Hankel denominators on a compact neighborhood, and conjugates the path-dependent exponential weight into a fixed Banach space. The high-degree cancellation is algebraic, and the reverse direction retains decay. This supports the bounded holomorphic residual map on the smaller fixed output width. The subsequent Cauchy remainder and Laurent correction estimates have explicitly recorded polynomial losses.

The recurrence e_(n+1)<=C delta_n^-40 e_n^2 and its normalization w_(n+1)<=w_n^2 yield summable map, modulus, and control increments. The induction keeps the geometry in the same finite-derivative neighborhood with a positive limiting annulus and modulus away from 0 and 1. The limit is an actual outgoing inner solution with both complete zero walls, rather than a formal sequence of trace corrections.

K correctly starts the cylinder construction with residual O(t), rather than O(t^2) at incompatible base parameters. Its subsequent control expansion uses the actual first inverse and has the stated sign c=t C(u)(cos chi,sin chi)+O(t^2). All bounds are uniform over the compact cylinder. The two boundary loops have opposite windings, with no assumed continuous selection of their interior zeros.

### General local analytic input

Module II is a substantive extension, and I checked the places where finite or entire incidence had been used. The carry-through requirements are its traces and finitely many derivatives on the controlled complex geometry, the actual outgoing solution with those boundary values, local Helmholtz validity for shell flux, and the two unchanged finite regular controls. The outgoing propagation operator itself is incidence-independent. No old argument used in this extension requires evaluating an arbitrary local g at remote tori or at infinity.

The X_L coefficient norm controls the needed complex compositions with a strict spatial margin. Conversely, the imaginary-sphere coefficient bound has a positive modified-Bessel radial factor and does not divide by an unexamined real Bessel zero. The separate real-sphere version in Module IV explicitly chooses a radius avoiding the finitely many possible low-degree zeros. Either supplied argument yields the necessary bounded X_(2L) norm from the larger complex ball. The truncations have the stated norm-one property and geometric tail.

Replacing the old finite-span composition bound by this X_L estimate leaves the same current real inverse, analytic remainder, shell-flux equation, and convergence induction. The output w is globally outgoing because it is the actual exterior Dirichlet solution determined by local boundary values; the input g itself is not claimed globally entire. The uniformly convergent explicit iteration supplies continuity of a selected section. This is the needed general local section, not merely an affine-path theorem or an assumed infinite-dimensional implicit-function theorem.

## 6. Actual torus response: hostile physical checks

### Kernel, inverse, and passivity conventions

The torus normal and area factor are those of the material-to-fluid normal. The azimuthal substitution gives exactly rho' J_b/(2 pi b); its infinite-line limit is i H_0^(1)(k delta)/4. The difference estimate treats the logarithmic diagonal and opposite-arc stationary endpoint. Differentiation in the source normal subtracts the differentiated area factor as in (2.6). The quadratic-contact bound for partial_n delta makes the remaining logarithmic terms integrable. The proof needs C-to-C operator convergence, not an unproved analytic-density norm.

The derivative in b uses the fixed theta integral. Its concentrated 1/b term at delta=0 is expressly retained. The low-t, nonstationary tail, and endpoint pieces give the claimed O(b^-1/2) operator error for the fixed positive tube. The off-diagonal azimuthal phases have nondegenerate stationary points and separation of order R; their averaged blocks are likewise small. Because the torus count, polar positions, and tube sizes are fixed first, the constants can then be beaten by one finite large R.

The combined-field signs pass the interior test: exterior zero trace implies interior trace -sigma, and its normal trace is i eta times that interior field. The imaginary interior Green identity forces it to vanish. This establishes the two-dimensional block inverse at real k without a bare-single-layer resonance assumption. The norm-small block perturbation includes all multiple scattering. An invariant axisymmetric solution satisfies the complete three-dimensional boundary value, and exterior uniqueness identifies it physically; no bound in the other azimuthal sectors is required for this construction.

### Actual plane load and its amplitude

The original load on a torus is exp(-ik R cos beta)exp(ik v). The outgoing kernel toward the central region contributes exp(ikR)exp(ik omega_phi.x). These give the phase exp(ikR(1-cos beta)), with the B_beta field and the sign in (4.2). The source-normal derivative contributes ik v_local.n, consistent with the combined potential. Its equivalent -S q representation has the same sign. The disk Wronskian calculation gives the coefficient 2i sin(beta) sum J_n/H_n exp(in beta), including every disk angular mode.

The reciprocal-log n=0 term dominates the explicitly uniformly summed n!=0 tail for a sufficiently small positive tube radius. The latter is bounded by the factorial series stated in (5.1)–(5.3); it is not a fixed-order asymptotic used without control of n. Thus one can fix a legal nonzero coefficient before taking the remote-radius limit. Passivity is not contradicted: the increasing torus circumference collects an extended unit-plane load, while a field radiated from the bounded center illuminates it with amplitude O(1/R).

### Real controls, all modes, and small return

The four-phasor formula realizes bounded complex coefficients through arccos of their real and imaginary parts. It does not take an argument of a varying coefficient. The fixed nonzero torus coefficient has one fixed argument, so the radius offsets remain continuous and periodic even when the desired coefficient crosses zero. Separate reference radii preserve separation of order R. All controls are real locations under the same unit plane; the density is always solved from the actual trace equation.

Finite regular axisymmetric modes admit the stated Bessel-beam quadrature uniformly on a fixed complex compact. The plane may be approximated there by a beam with small positive beta only as a *desired local correction*: the physical illuminating plane remains unchanged. Choosing quadrature and count first and R last preserves this distinction. The approximation controls the complete local analytic field, not just finitely many far-field coordinates.

An outgoing central w with bounded fixed-sphere Cauchy data is O(1/R) on the remote tori by its exact Green representation. The fixed regular control modes also decay O(1/R) on real remote surfaces. The torus inverse and central evaluation therefore give O(1/R) feedback on any prescribed fixed larger complex ball. An arbitrary local g is never evaluated at infinity. The axisymmetric Green correction has the same bound; no unrestricted m!=0 Green estimate is silently used.

## 7. Compact joint degree and complete reconstruction

The order of choices is coherent: fix the central analytic spaces and safe geometry, choose small positive t, choose the boundary-control margin and rho, fix the finite illumination quadrature/tube/count data, and then choose one sufficiently large finite R. The target family q_lambda is close enough to q0 for the local section. The torus illumination error and central feedback then map the whole closed rho-ball into a strictly smaller ball.

Continuity at the compact base family gives a uniform rho on both boundary loops; it does not require compactness of the entire input ball. The larger X_(2L) output bound supplies actual compactness of T and the explicit finite-projection error. The coefficient spaces are real spaces of complex-valued fields, so both real dimensions of each complex coefficient are retained.

For F_N=(v-P_N T,c), the first component stays nonzero on the v-boundary throughout the T homotopy. On the annular boundary the control component and its straight homotopy remain nonzero for every v in the ball. The product degree therefore equals the outer winding minus the inner winding, which is nonzero. Compactness of the exact image, not a presumed continuous choice of separate fixed points, yields a full-space convergent subsequence. The projection errors go to zero in X, giving v=T and both real coefficients c=0 exactly.

At that simultaneous root,

    g = q_lambda+v = U_C[p]+S_C[w] = p+S_C[p+w].

The local section says g+w=0 on both whole central walls. The globally defined U=p+w+S_C[p+w] consequently vanishes there and on every whole torus wall. Its scattered part is outgoing; w has no singularity outside A, and the torus potentials have no source outside C. Thus U is a genuine solution on the entire exterior of A union C. Restricting the same scattered field to the exterior of B union C produces the second physical problem with the identical unit-plane incidence. Equality is of the complete complex far field, as the scattered functions agree on the common unbounded exterior.

The nested central components have a positive separation and remain distinct. Every torus is finite, has positive fixed tube radius, and is separated from all other materials. The meridian half-plane minus the finitely many torus disks and the bounded central ball-like material stays path connected; revolution supplies connected three-dimensional exteriors. No channel is closed by a limiting construction. The final central boundaries and circular torus boundaries are real analytic and one-sided. The degree-selected parameters correspond to one actual finite geometry, not R=infinity.

Finally, y=k O^T x with O e_z=d maps the unit normalized plane to exp(ik d.x) with coefficient one. The far field transforms by k^-1 f0(O^T theta). This preserves exact equality, distinctness, regularity, positive separation, and connected exterior for the fixed original k,d.

## 8. Errors, unsupported implications, and limits of this review

No specific false line or unsupported carrying implication was identified in the selected complete candidate. In particular, the formerly conditional SECTION in Module IV is addressed by the separate new Module II argument rather than inherited from a finite-incidence theorem. The retained historical scope-limit sentences are not assertions that the later displayed arguments have already been verified.

The result of this review is **no error found**, not a guarantee that a 241,988-byte research proof contains no error. It records what was actually reconstructed: all carrying modules, the physical endpoint, the norm and compactness mechanisms, and the exact certificates. No native independent verifier return, formal build/axiom audit, expert peer review, or validated numerical geometry is claimed. In particular this reviewer does not label the original conjecture refuted; root must adjudicate the required verification evidence.

There is no first unsupported mathematical arrow identified by this review to request the author to repair. The outstanding acceptance gate is the required actual independent verification of these exact frozen bytes and root adjudication. A later finding affecting any carrying module defeats this terminal candidate and must be recorded without relying on this no-error-found report as authority.

## 9. Reproducibility

From the generation workspace, use the authorized existing executable with the two scripts in this review directory:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe staged_continuation/continuation_093/reviews/PHYSICS/candidate_001/CERT_MAIN.py
    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe staged_continuation/continuation_093/reviews/PHYSICS/candidate_001/CERT_RESONANCES.py

`CERT_MAIN.py` is the complete first embedded certificate code. The resonance replay uses the complete embedded radial definitions plus the same five nonzero tests, without accessing an old provenance path. Both actual exits were zero. The saved raw logs and generated JSON are computational evidence only for their stated interval and finite-coefficient claims. They do not numerically solve scattering, prove the analytic estimates by computation, or produce an explicit numerical counterpair.

`READ_COVERAGE.json`, `BINDING.json`, `STATUS.json`, `EXECUTION_LOG.json`, and `CHECKSUMS.sha256` record the exact coverage, scope, execution and artifact hashes. No frozen source or other review was edited.
