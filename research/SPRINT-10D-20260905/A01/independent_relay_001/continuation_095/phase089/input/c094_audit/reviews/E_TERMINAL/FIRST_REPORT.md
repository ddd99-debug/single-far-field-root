# E_TERMINAL independent first report

Overall assessment: VERIFIED_IN_REVIEW

This is an independent informal reconstruction of the selected frozen counterpair proof. I found no carrying mathematical gap or counterexample to its selected conclusion. One literal operator-norm sentence has the EXPOSITION_ONLY defect described below. This assessment is an audit result for the root adjudicator; it does not edit canonical mathematical status, replace the independent service, or claim a formal proof.

## Input, exposure, and audit boundary

- Role: nonauthor E_TERMINAL. RH_MODE=AUDIT_RH. Requested model gpt-6-astra, reasoning effort ultra; effective backend identity UNKNOWN.
- Frozen anchor supplied by the coordinator: b4967d7ef36138eab49376563c45348ac0b0be41. No Git operation was performed.
- Frozen proof SHA-256: 77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f. Its local bytes were hashed before reasoning about the proof.
- Initial reads were my own INPUT_BINDING.json and input/ORIGINAL_PROBLEM.md, SUBMITTED_STATEMENT_REQ1.md, ERRATA.md, followed by SUBMITTED_PROOF_REQ1.md. The coordinator corrected the abbreviation S/BOUNDARY.json to staged_continuation/continuation_094/BOUNDARY.json, which I then read. No other review, old service return, author RESULT, acceptance report, controller, or outside-workspace material was opened.
- Mandatory ERRATA disclosed a historical correct verdict with zero critical errors/gaps and other claimed reconstructions. This metadata was visible and was not a premise. The proof itself also contains historical author scope and correction prose. I do not describe this context as pristine blind.
- All authored artifacts, downloaded primary sources, extracted source text, and computation outputs are in reviews/E_TERMINAL. No descendants, new model session, verifier, service change, installation, Git, Goal, or Lean operation occurred. The coordinator handles native memory persistence; I did not create an unauthorized alternate memory directory.

The original quantifiers were checked: an existential pair at the already fixed k>0 and d suffices for alternative B, even though it lies in a specially constructed real-analytic axisymmetric subclass. The original class permits disconnected obstacles and boundaries. The candidate does not need to prove uniqueness for arbitrary geometry.

## Read coverage

The complete mathematical narrative in the 2,034-line frozen proof was read, including the original auxiliary source argument, the all-mode inverse, N/R/J/K, SECTION, the torus analysis, and the compact return. Initially truncated terminal output was followed by narrower reads. The main interval source was inspected and executed. Both embedded JSON certificate objects were parsed and compared with new replay output; they match exactly. The separately embedded radial definitions were inspected and replayed with only their output adapter changed, avoiding the historical script's outside-input path.

| Carrying portion | Assessment | Reconstruction actually performed |
|---|---|---|
| Base, full real trace equation, radial tail and finite core, lines 45–424 | VERIFIED_IN_REVIEW | Algebra, row-zero redundancy, shifted band structure, complete-tail bounds, directed arithmetic, determinant signs, entire velocities and outgoing reconstruction |
| Actual-source and finite correction argument, lines 627–1008 | VERIFIED_IN_REVIEW | Combined potential at a sphere, complex rotation of the actual source, full radial continuation, conformal/radial chart, two real finite controls, actual residual and flux boundary |
| N, lines 1011–1236 | VERIFIED_IN_REVIEW | Variational outgoing DtN, rotation norm and quarter powers, conformal scalar equation, exact outgoing Green kernel, exact angular-width propagation and inverse |
| R, lines 1241–1344 | VERIFIED_IN_REVIEW | Weighted Hilbert completion, variable-Q identification, deformed real projection, complete shape derivative, scalar flux elimination |
| J/K, lines 1349–1581 | VERIFIED_IN_REVIEW | Uniform finite-derivative geometry bounds, corrected derivative domain, Laurent normal realization, complex-Q Taylor bound, summable iteration, uniform cylinder and winding |
| Module II / SECTION, lines 1586–1648 | VERIFIED_IN_REVIEW | General analytic local input, exact Banach norm and compact inclusions, incidence-dependent uses in N/R/J/K, uniform continuous section |
| Module III, lines 1653–1895 | VERIFIED_IN_REVIEW | Actual torus operator and density, diagonal and opposite-arc estimates, mutual interactions, physical plane coefficient, nonzero disk amplitude, periodic real controls and small backreaction |
| Modules IV/V and terminal construction, lines 1900–2034 | VERIFIED_IN_REVIEW | Coupled finite-dimensional degree, compact full-series limit, both own scattering domains, common tori, exact original-plane endpoint, finite choices and scaling |
| Historical publication provenance, old service validation, and bibliographic claims that a previous agent read a given paper | NOT_REVIEWED | Not imported as mathematical premises and not independently reconstructed from private history |

The following discussion gives substantive checks, rather than treating that table as evidence by itself.

## 1. Full linear inverse and spectral boundary

For the explicit a and b=a+2pi, the two radial modes l=0 and l=3 have zero trace at both radii. The Wronskian gives gamma=-1/a^2 and the outer derivatives alpha=-1/(ab), beta=-1/(b^2 E_3). Because Im zeta=v=1/10, neither gamma(1+zeta P_3) nor alpha+beta zeta P_3 can vanish at a real point: its imaginary part would force P_3=0, leaving a nonzero constant. This is not a claim that the separate factors are zero-free at complex arguments.

Expanding Im(B# E((1+zeta P_3)h)) gives the entire matrix A displayed in the proof. The two-M term retains every intermediate mode. At row zero only the intermediate degree 3 can contribute; Im E_0=Im E_3=0 and alpha E_0=beta E_3=-1/b^2 make that row identically zero. This is exact, not an interval containing a small number.

The shifted tail is essential. For row n+3, the leading off-diagonal shifts are forward by 2, 4, 6; the only backward terms carry the superfactorial imaginary radial factor. The real radial recurrence has the stated invariant interval .97<=R_l<=1. Its telescoping sum bounds the infinite product, and the regular Bessel series supplies the superfactorial j_l/y_l ratio. These estimates justify the all-mode row bound, independently of the finite cutoff. The finite core includes columns through 40 and all banded contributions. An exact-decimal preconditioner with a rigorously bounded residual proves invertibility on l-infinity; the computed inverse is not substituted for an exact inverse.

New replay results are in certificate_replay.py, certificate_replay.log and CERT.json. The proof's analytic tail bound is enclosed near 0.03596497180605. The whole interval u in [.08,.09] has a certified preconditioned residual bound below 0.288140. The exact compatibility determinants lie in the coarse intervals (53365,53367) at .08 and (-41184,-41181) at .09; the u=0 value is positive. The two endpoint column errors are below 3e-63 after the full infinite-tail residual is included. REPLAY_COMPARISON.json confirms exact structural agreement with the embedded certificate.

The second replay reproduces the nonzero radial mismatches at l=1,2,4,5,6. For all l>=7, the real radial energy identity excludes another resonance because l(l+1)>b^2. Consequently the axisymmetric shell eigenspace at the base has exactly the two relevant radial/angular sectors. The full three-dimensional base eigenvalue also has the usual m-degeneracy in l=3; the proof never assumes simplicity. Real and imaginary parts of the complex shell field may therefore be independent Dirichlet eigenfunctions without contradiction.

The weighted-Hilbert upgrade in R was checked separately. In unnormalized Legendre coefficients the weight is e^(sigma n)(n+1)^(-1/4), not e^(sigma n)(n+1)^(1/4). On a sufficiently remote tail, weighted forward shifts remain small and the backward terms tend superfactorially to zero. The finite band gives row bound <.1 and column bound <1.2, hence an l2 Schur bound <1/2. Fixing the finite head of the l-infinity solution and using tail uniqueness identifies the weighted solution with it. This supplies the actual Hilbert inverse, not an unjustified change of sequence norm.

## 2. Actual outgoing propagation and the deformed real inverse

The variational construction uses the physical outgoing spherical DtN at a fixed external sphere. Its imaginary multiplier is 1/(kR^2|H_l(kR)|^2)>0. A homogeneous kernel has both Cauchy data zero at that sphere, and its radial harmonic ODE then makes it zero. The compact perturbation argument proves the reference inverse without imposing a Dirichlet nonresonance assumption on the shell. For real small embeddings the pulled-back coefficients come from a true diffeomorphism; conormal and outgoing gluing signs agree with the physical normal.

The complex-rotation identity is first physical for real rotations and then continued coefficientwise. For a zonal degree l, the squared rotated norm is P_l(cosh(2tau)), of size e^(2tau l)/(l+1)^(1/2). Thus the H^(1/2)->H^(-1/2) variational estimate gives exactly A_tau^(1/4)->A_tau^(-3/4). Omitting that quarter-power shift would be wrong, but the frozen proof retains it.

I independently checked the conformal gauge. With physical meridian coordinates Z,Y, setting v=sqrt(Y)u, then v=sqrt(sin theta)y, produces

    y_ss -(N+1/2)^2 y + [k^2 e^(2s) J + (J/M^2-1)/(4(1-mu^2))]y=0.

The pole numerator vanishes, and the limiting potential is -r^2 S(Phi)(+/-r)/6. Both axes are retained. The outer conormal Jacobian M sqrt(J) yields precisely the outgoing operator in (13), including its gauge terms. The Wronskian gives the Green kernel's derivative jump +1 and the Robin lift -G(s,0).

The identity w(s)-w(s')=s-s' cancels the forward angular exponent in the Green estimate; the reverse exponent is decaying. There is no claimed two-derivative gain at this critical weight. The bounded Neumann solve retains the actual outer outgoing DtN. Its glued field is an actual outgoing solution on the inner obstacle's exterior, so the normalized propagation is not merely a formal boundary operator. Its spherical diagonal tends to Q^(1/2), stays nonzero in the finite head, and therefore remains invertible under the stated small perturbation.

R uses the real decomposition f=R f+zeta S f. At the base R B=alpha, so the denominator is a real-phase combination, not B itself. The deformed b_R remains separated from zero on the required ellipse. Normalizing by D_n(Q)=(Q/qbar)^(n+1)D_n prevents comparison of different exponential scales. Conjugation by Q^(-N) transports an output multiplier at width T to the correct input width sigma. The resulting augmented map with two real coefficients is a perturbation of the full base isomorphism.

After solving the projected equation, R V=0 and all nonconstant coefficients of S V vanish. Thus V=zeta c with c real. The shape derivative includes the entire outgoing correction and the outer normal evaluation. At an actual new configuration, Green's identity in the genuine shell gives a scalar coefficient tending to -4pi b^2 v alpha, which is nonzero. It therefore controls c by the true quadratic remainder. No equality of fields in an inaccessible region or unexplained omission of the inner normal source is used.

## 3. Uniform iteration and SECTION

The independent normal velocities are represented by the complete Laurent formulas in J3. Their mean difference is handled by the real modulus increment. The negative and positive Laurent coefficients both have the required H decay because Q^n e^(-sigma n)=e^(-H n). This gives one common conformal annulus, including both poles, rather than silently asserting that independently updated graphs already share a chart.

The frozen correction uses the twelve-derivative Xi estimate on H-3delta, as explicitly corrected in its text and ERRATA. It does not rely on the initially displayed H-2delta derivative domain. Fixed pole disks have a positive geometric margin from the original annulus boundary; they avoid a false raw-mu derivative count near +/-1. The tangential outer term is Im f times partial_theta F and is quadratic in the current residual. It is retained.

For complex Q near its positive real interval, the transformed radial kernels use one branch of log Q and a fixed parameter interval x in [0,1]. Conjugating by Q^(-xN) leaves uniformly bounded kernels. The complex parameter argument concerns the analytic continuation of operator coefficients, not a physical complex obstacle. On a disk of radius proportional to delta/B, Cauchy's estimate gives the stated quadratic residual bound. The scalar induction with A=C delta0^(-40) 2^80 yields w_(n+1)<=w_n^2 and summable geometry/control increments on a positive limiting annulus. These estimates maintain the uniform neighborhood at every stage.

K starts this same iteration from round walls with residual O(t), uniformly over the full compact (u,chi) cylinder. It does not need a compatible initial phase. Its first control increment is t C(u)(cos chi,sin chi), with the sign fixed by rows 1 and 2. Every later control increment is O(t^2). The opposite determinant signs give opposite boundary windings; no continuous choice of an interior zero is assumed.

For Module II, I traced the incidence-dependent uses through the preceding chain. They are boundary/complex-embedding values with finitely many derivatives, the actual exterior solution with those boundary data, Helmholtz validity in the real shell, and additive finite regular-mode controls. The finite-dimensional recovery of incidence coefficients from exterior Cauchy data in the earlier auxiliary source theorem is not used to establish SECTION: here the input norm directly bounds the incident traces, and the outgoing output is bounded directly by the exterior inverse. It would be wrong to extend that earlier finite-dimensional recovery claim to arbitrary g, but no such extension is needed in the carrying section argument.

The X_L norm controls all required complex spatial arguments after L is fixed sufficiently large. Evaluating regular modes on an imaginary sphere gives coefficients bounded by (2l+1)M/r^l without a real Bessel-zero denominator; choosing r>2L proves the compact X_(2L)->X_L inclusion. Consequently the general local input stays within the same uniform analytic iteration. The local field need not be entire at infinity. The output w, obtained from its actual trace on A, is nevertheless globally outgoing on G_A, with bounded continuous Cauchy data on a fixed enclosing sphere. This is the relevant SECTION conclusion.

## 4. Actual finite tori and physical controls

For one torus, direct azimuthal integration gives the single-layer kernel rho' J_b(delta)/(2pi b). The infinite-line kernel is i H_0^(1)(k delta)/4. The near-diagonal logarithmic factor, the opposite-arc stationary contribution, and source-area differentiation in the double layer are all present. I checked the split at sqrt(b), the integration-by-parts tails and the endpoint interval of size b^(-1/2). Differentiating in theta coordinates avoids differentiation of a moving singular endpoint. At delta=0, the concentrating term in partial_b J_b contributes 1/b; the proof explicitly retains it. These estimates suffice in C(Gamma)->C(Gamma), so no analytic-density norm is being assumed.

The two-dimensional combined-field operator is Fredholm and injective by the outgoing exterior and dissipative interior argument, including at interior Dirichlet eigenvalues. Off-diagonal averaged torus kernels have two nondegenerate azimuthal stationary points with distances comparable to R; their C->C blocks tend to zero. The actual finite block inverse therefore includes every repeated interaction. Working in the invariant axisymmetric sector is sufficient to construct the full physical solution by its whole boundary trace; no uncontrolled inverse on other azimuthal sectors is required.

The plane trace is exactly exp(-ikR cos beta) exp(ikv). The separated local expansion has the plus sign omega_phi dot x. Combining it with the area factor gives exp(ikR(1-cos beta)) C_(beta,a) B_beta(x). I independently recomputed the disk normal derivative and its Fourier integral: the coefficient is 2i sin beta sum_n (J_n/H_n^(1))exp(in beta), as written. The uniform small-radius bound on the full n!=0 sum follows from the factorial leading Y_n term and is O((ka)^2); it does not use fixed-order asymptotics in an infinite sum. The n=0 reciprocal-log term therefore makes the coefficient nonzero for a sufficiently small fixed positive tube radius.

Four real phase families realize arbitrary bounded continuous complex coefficients without taking an argument of a coefficient that may vanish. The strict bound on the coefficient range keeps the arccos choices continuous and periodic. Every phase is implemented by a bounded real radius offset from widely separated finite reference radii. Tube radii, angular locations, quadrature size and torus count are fixed before R is chosen. The incident plane has not been replaced by a prescribed density or a Bessel beam; Bessel beams describe the locally produced scattered field.

For a central outgoing w with fixed-sphere Cauchy bound M, its trace on every torus is O(M/R). The actual torus inverse followed by local evaluation gives O(M/R) return on any fixed larger complex ball. Finite regular controls have the same remote decay. This estimate is uniform over the section's local ball and compact parameter annulus. Its larger complex ball yields the compact X_(2L) bound needed in Module IV.

## 5. Coupled degree, finite endpoint, and original quantifiers

The simultaneous equations are v=T(v,lambda) and c(v,lambda)=0. The real finite-dimensional spaces have both real and imaginary coefficients; c remains a map to R^2. On the v-boundary, the identity component cannot vanish because ||P_N T||<rho. On the annular boundary, the c-component and its straight homotopy to c(0,lambda) stay away from zero. Thus the homotopy to (v,c(0,lambda)) is valid on the entire product boundary. Its degree is the outer minus inner winding, which is nonzero. The finite roots have a subsequence converging in X because the feedback image is bounded in X_(2L) and the coefficient projection tails are explicit. The limit solves the full field equations; finite projections do not become endpoint data.

At the simultaneous root, c=0 and the local identity is

    g = p + S_C[p+w].

The single global field U=p+w+S_C[p+w] is defined on G_(A union C). It has zero trace on every torus wall by the definition of S_C, and on both complete central walls because locally it equals g+w. Its scattered part is outgoing and source-free throughout that exterior. Restricting the very same field to G_(B union C) gives the second physical solution. The shell B minus closure(A) is genuine fluid for the first obstacle and carries this actual field; it is not silently discarded or identified with a hidden component.

Both exteriors are connected. In a meridian half-plane, the finite torus disks lie away from the axis, are mutually disjoint, and are separated from a central ball containing either central material. Paths around those disks and the central material yield paths to infinity; revolution retains fluid access through the torus holes. Small analytic central deformations preserve the ball-like topology and positive separation. The same common torus family belongs to both obstacles, and the separated central components keep them distinct.

All necessary inequalities are strict after finite choices. Therefore selecting one sufficiently large finite R and one sufficiently small positive fixed tube radius is an exact existential construction. Numeric coordinates are not required by alternative B. Scaling y=k O^T x, Oe_z=d, retains incident coefficient one and gives f(theta)=k^(-1)f_0(O^T theta) in the specified normalization. Equality of the normalized full complex far fields consequently becomes equality at the originally fixed k and d.

## 6. Exact hostile tests against primary uniqueness results

Native theorem searches were run first; their returned results did not supply the needed containment/symmetry theorem. I then downloaded and extracted the following primary papers into this review directory and read the relevant statements and proofs.

Stefanov–Uhlmann, *Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering*, Theorem 1: for fixed k and incidence, obstacles between O_- and O_+ are uniquely determined when Vol(O_+ minus O_-)<omega_n k^(-n). Its proof reduces the difference region to a Dirichlet eigenfunction and applies the stated Poincare bound. Here the normalized shell already has volume (4pi/3)(b^3-a^3), much larger than 4pi/3. Common remote components do not shrink that shell. Thus nesting alone does not meet this theorem's hypothesis. The entire source and proof were read from https://www.math.purdue.edu/~stefanop/publications/obst.pdf.

Borges–Lai, arXiv:2005.01541, Theorem 3.1: two axisymmetric scatterers with the same axis are uniquely determined by one plane incidence when its direction is not parallel to that axis. The proof produces infinitely many nonzero azimuthal modes and hence too many eigenfunctions in a bounded difference region. Here d is the symmetry axis, so only m=0 is excited and that key hypothesis fails. Finite spectral multiplicity therefore gives no contradiction. The relevant proof was read in the downloaded original arXiv PDF, pages 6–7; https://arxiv.org/abs/2005.01541.

DLMF 10.8.1–2 and 10.9.9 were checked at their primary pages for the exact integer-order Bessel series and oscillatory integral conventions: https://dlmf.nist.gov/10.8 and https://dlmf.nist.gov/10.9. The sign and factor in J_infty=(pi i/2)H_0^(1) agree with the proof. Two guessed formula sub-URLs failed; the main-page locator then supplied the actual formulas. These failures remain in the raw source-check files.

No historical open-problem status was used as an objection. No Schiffer/Pompeiu identification was used. Neither symmetry, an injective first shape derivative, nor local uniqueness was promoted beyond its exact hypotheses.

## 7. First precise issue and remaining review boundary

EXPOSITION_ONLY — lines 1361–1369, especially line 1364. The whole r-times rotation-differentiated expression cannot literally have an H^(1/2)->H^(-1/2) operator bound for r>0. A constant radial perturbation has conormal difference with leading multiplier -epsilon(l+1); rotation differentiation adds l^r. The intended and sufficient bound applies separately to each operator derivative in the Leibniz sum, with the differentiated datum measured in H^(1/2). The subsequent (J2) already states the appropriate higher input A_tau^(1/4+r) norm, and follows from that same displayed sum and rotation estimate. FIRST_ISSUE.md preserves the exact test. This is not a new theorem-sized repair and is not a counterexample to (J2) or to the terminal construction.

NOT_REVIEWED — historical source-reader claims, private publication binding and the old independent service's conclusions. The missing numbered Chandler-Wilde locator remains a bibliographic limitation; the actual variational statement used here has a direct proof in the frozen text, which was reconstructed. No uninspected service result is used to close a mathematical arrow.

I identify no first unsupported carrying implication in the frozen mathematical argument after this reconstruction. If another review supplies a precise defect, it must be checked against its full hypotheses and downstream dependence in a separate post-freeze supplement. This first report will not be rewritten to incorporate such later exposure.

## Reproduction

Use the already installed interpreter to run certificate_replay.py, radial_replay.py and compare_replays.py from this directory. The first source was extracted from the first embedded Python block without changing its mathematics. The radial replay uses the separately embedded radial definitions and only replaces historical input/output routing. The saved logs and JSON give actual executions, not expected output. Full computational outputs do not substitute for the analytic infinite-tail and function-space reasoning described above.
