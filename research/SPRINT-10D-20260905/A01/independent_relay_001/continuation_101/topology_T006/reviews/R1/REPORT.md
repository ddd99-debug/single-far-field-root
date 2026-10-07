# C101 / c018_topology/T006 — independent nonauthor review R1

Terminal verdict: **PROVED**.

This verdict concerns only the exact local finite-inner/unrestricted-outer exclusion stated in submission01. I independently reconstructed its argument and found no unsupported carrying implication. It is an expert mathematical review, not a proof-service return, formal verification, root adjudication, or a general CB/SC conclusion. I supplied no carrying patch and made no change to the submitted object.

## Role, binding, and independence

Role: fresh independent NONAUTHOR R1; RH_MODE=RETHLAS_ONLY; fork_context=false as instructed; no descendants. Requested model/effort: gpt-6-astra / ultra. Backend: UNKNOWN. This interface supplies no independent attestation of the effective model or reasoning-effort setting; I did not change configuration, launch a replacement model, or claim verified runtime attestation. The model-setting audit therefore remains an operational limitation, distinct from the mathematical assessment.

Reviewed in full: `submission01/STATEMENT.md` and `submission01/PROOF.md`. Also read the complete dependency manifest and freeze binding. Their actual SHA-256 bindings are:

| File relative to results/c018_topology/T006 | Bytes | SHA-256 |
| --- | ---: | --- |
| submission01/STATEMENT.md | 3651 | a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518 |
| submission01/PROOF.md | 34497 | 3cb5e977e341f56b6f0f4065f07dfd2ffc75738646d34520a35c2e4054d98c23 |
| submission01/DEPENDENCIES.json | 1447 | 0458330cae1b2ee50378cc1d082a1de2de0b69a9f92ae74f37a057e1ed38d137 |
| submission01/FREEZE_BINDING.json | 1560 | f857e9b89a59bd59f0bf219a1d18aacf79666f614c66cfd8f1df30bed24b9d40 |

The first two equal the hashes in the review request. The first three also equal the freeze manifest entries. The repeated theorem statement at the end of PROOF matches the STATEMENT body exactly, excluding its document title and surrounding whitespace. The object was hashed again by the final successful exact-check run.

I did not read author/lead RESULT files, other reviewer reports, proof-service returns, historical acceptance reports, or author source-assembly scripts. No such verdict was a premise. All writes are confined to `results/c018_topology/T006/reviews/R1/`.

## Statement and hypotheses actually assessed

Fix the original k>0 and unit direction d, with the specified rotation O. For each fixed finite N, all real inner harmonics of degrees 0 through N are allowed. The outer graph is an arbitrary smooth real function subject only to the stated small C2 bound. The incident family is exactly (S1), with real z,c1,c2,t and the specified compact lambda cylinder; no extra incident amplitude or control is introduced.

The conclusion is the existence of a positive delta_N, uniform on that compact lambda cylinder, excluding a complete outer zero wall of the actual inner-obstacle outgoing solution when 0<t<delta_N and the stated geometry/source deviations are small. It is not a claim about t=1, an unrestricted inner graph, or a nonlocal outer geometry.

The relevant finite parameter chart has dimension (N+1)^2+6: inner coefficients, t,z,c1,c2,u,chi. At u-interval endpoints the formulas extend analytically to an open real neighborhood; chi has ordinary local charts on the circle. Thus the use of a manifold in curve selection does not silently treat a closed cylinder as a boundaryless chart. The analytic-arc obstruction remains valid in these slightly enlarged source charts since v stays fixed and nonzero.

## Independent reconstruction

### 1. Radial seed, Wronskians, and denominators — PROOF lines 46–116

The chosen positive T satisfies 2T^2+15T+75-20*pi^2=0. The definitions give a>0, b-a=2*pi, and ab=T. Put A(r)=15-6r^2 and B(r)=r^3-15r. Periodicity of sine and cosine reduces the numerator of phi_3(b) to

    A(b)B(a)-B(b)A(a)
      =(a-b)[15(a^2+b^2)-75ab-225-6a^2b^2].

Using a^2+b^2=4*pi^2+2T gives the displayed zero factor. The degree-zero wall follows directly from b-a=2*pi. My independent integer-polynomial check confirms this factorization and reduction; it uses no numerical radius enclosure.

The stated Wronskian is positive: j_l*y_l'-j_l'*y_l=1/r^2. Consequently phi_l'(a)=-1/a^2, not +1/a^2. The identity phi_l=-i H_l(a)j_l+i j_l(a)H_l has the submitted signs. It exhibits the regular incident part and the outgoing Hankel part, whose sole singularity is at the excluded origin.

At l=0,3, the two real radial value vectors at a,b are proportional. Their factor E_l is real and nonzero, even if an individual j_l vanishes. Hence phi_l'(b)=-1/(b^2 E_l), E_0=a/b, alpha0=-1/(ab), and beta0 is real and nonzero. These are radial derivatives in the outward normal direction of each material sphere. They also are the derivatives used in the radial shape pullbacks; no fluid-domain inward normal is substituted at a.

For all real r>0, the Wronskian prevents j_l,y_l from vanishing together, so every H_l(r) denominator is nonzero. For Q1,Q2, after the common positive prefactor 1/(ab) is removed, Im(H_j(b) conjugate(H_j(a))) equals respectively

    (a-b)/(ab),    3(a-b)(ab+3)/(a^2 b^2).

These are nonzero. Moreover j_j(b)H_j(a)-H_j(b)j_j(a)=i phi_j(b), while the preceding imaginary part is -phi_j(b). Thus the actual Q denominators are nonzero. The additional factors alpha0, v and H_j(a) are also nonzero. No complete shell-spectrum assertion or simple-eigenvalue assumption is needed.

I also checked lemma R's irregular-series estimate. For integer l,m>=1, m*abs(2l-2m+1)>=l. Its consecutive-term bound therefore gives an O(1/l) remainder uniformly on each fixed complex compact away from zero. Differentiation gives the logarithmic derivative estimate; the regular-to-irregular ratio is factorially small. These estimates genuinely concern the entire high-degree tail.

### 2. Actual outgoing solution and analytic parameter dependence — lines 118–146

The forward solution is constructed on the entire moving inner boundary, using the outward material normal and the combined potential D-iS. For this convention the exterior trace is T_r=1/2+K_r-iV_r. On the sphere its eigenvalue is

    i a^2 H_l(a)[j_l'(a)-i j_l(a)].

The bracket cannot vanish for real a, since j_l and its derivative cannot both vanish. The radial estimates give a limit of 1/2. Spherical harmonics are a complete orthogonal basis, so the finitely many lower degrees and the limiting bound together give a bounded inverse on the full L2 space.

For complexified small C2 graphs, the distance branch remains fixed, and tangency makes the double-layer numerator quadratic in angular separation. Both kernels have an integrable inverse-distance bound; kernel differences have an additional small graph factor. Schur bounds and removal of a shrinking diagonal strip justify operator-norm holomorphy. The Neumann inverse consequently gives analytic densities. This is a forward exterior Dirichlet inverse; it asserts nothing about inversion of a real two-wall matching map.

Separated observation kernels give joint analytic dependence of the actual field near b, including angular coordinates. Radiation is imposed only on the scattered potential. The outgoing uniqueness theorem identifies this constructed solution with the physical one. If the whole outer trace vanishes, restricting this same scattered field to the exterior of B supplies B's solution. In particular the proof never evaluates B's field in its own solid and never substitutes an independently chosen shell field.

The analytic/PDE background used here includes the exterior layer trace jump, exterior radiating Dirichlet uniqueness for smooth bounded obstacles at real positive frequency, completeness of spherical harmonics, and standard Banach-space holomorphy facts. These are not additional special shell obstructions or hidden spectral hypotheses. The manifest's single primary-paper entry should not be interpreted as claiming that ordinary analytic/PDE foundations disappear.

### 3. One-sided Eulerian jets and all pullbacks — lines 177–224

The thin collar has width d<pi/2 and stays below a fixed sphere R=a+d. Its outer trace is analytic in every required Sobolev norm by separated observation kernels. The map Psi_s shifts only the radial coordinate near a and is the identity near R. Its image is the actual fluid collar, with zero trace on the actual inner wall.

For zero endpoint data, w=rv gives the claimed exact energy identity and the lower eigenvalue estimate (pi/d)^2. The reference operator -Delta-1 is therefore coercive. Rotations tangent to both collar boundaries, followed by the radial equation, give the stated Sobolev regularity. Analytic perturbation in H^(q+2) to H^q yields analytic pulled solutions for every fixed q; a common analytic radius for all q is unnecessary.

On each fixed interior subcollar, Taylor expansion of V_s=U_s composed with Psi_s gives (C3b.1). Its terms other than U_n use only earlier Eulerian coefficients. Induction extends U_n smoothly to a from the fluid side and gives recurrence (4). This argument does not require values of nonzero-s fields at points covered by the moving material. Near b there is already a common fluid neighborhood, so the ordinary outer pullback is legal. Differentiation of the complete outgoing expansion beyond a fixed containing sphere preserves outgoingness of U_n-g_n.

This is a substantive justification in the frozen proof itself, not a boundary-regularity patch supplied by this reviewer.

### 4. Source derivatives and finite inner all-m induction — lines 148–175, 328–340

The translation is exactly e^(-iz)f(y+ze3). Its nth parameter coefficient contains finitely many spatial derivatives, of order at most n. The displayed partial_3 recurrence has the correct signs and changes the maximum regular angular degree by at most one. The u,chi coefficients and both real controls introduce no new angular functions. The factor 1-t contributes -kappa H(0) at the first nonzero plane order; it is retained in the proof.

Formula (C3.1) contains the t,z,c and both lambda derivatives, including z derivatives of the controlled sources and lambda derivatives multiplying the controls. Repeated Taylor composition therefore includes their mixed derivatives. The coordinate identity for center speed is consistent; it does not create another source-control column.

Before the first plane order, products of finitely supported inner-radius jets with radial derivatives of earlier fields remain finite sums of spherical harmonics, including nonaxisymmetric orders. Radial differentiation does not enlarge angular support. Solving the spherical outgoing Dirichlet problem mode by mode then preserves finite support since H_l(a) never vanishes. No uniform angular bound in Taylor order is needed. In particular this induction does not set azimuthal orders to zero.

### 5. Exact elimination of an unrestricted outer wall — lines 243–275

Writing f=X+iY, the two real components are R_lambda f=X-uY/v and S_lambda f=Y/v. Thus f=R_lambda f+zeta S_lambda f, with the sole component denominator v=1/10. After removing the specified source phase, the seed's R component is exactly phi0(r), whose radial derivative at b is the nonzero constant alpha0.

The analytic implicit-root argument consequently solves R_lambda W_eta(r,theta)=0 uniquely in a uniform radial strip about b. Compact angular charts give a common strip and compatible analytic roots. Every sufficiently C0-close smooth outer zero graph lies in that strip and must equal this root, irrespective of its harmonic support or higher derivatives. The root itself can have infinitely many angular coefficients.

The remaining Z(eta) is real analytic into real L2 on the whole sphere. The scalar integral of Z squared is a continuous quadratic polynomial of that Hilbert-valued analytic map, hence is real analytic in finitely many parameters. It vanishes exactly when the complete smooth residual vanishes everywhere. This is an exact zero-set encoding, not replacement of infinitely many equations by a finite angular test or a claim of quantitative stability.

### 6. Full plane tail, parity, and first nonzero order — lines 277–342

The inner ball's actual plane total field has every index in the submitted expansion, with coefficient F_l=(2l+1)i^l[j_l(b)-E_l j_l(a)] at b. Particular indices such as 0 and 3 vanish at the seed; the text's phrase "All l occur" is understood as retaining the complete expansion, not asserting that every coefficient is nonzero.

For large l, with A_l=b^l/(2l-1)!!, the incident term is i^l A_l(1+O(1/l)), while the scattered correction has relative size O((a/b)^(2l+1)). Multiplication by P3 has only the four indicated shifts. Its coefficient from F_(l-3) is

    d_l=(5/2)*l(l-1)(l-2)/[(2l-1)(2l-3)(2l-5)] -> 5/16.

That term dominates F_(l-1) by two powers of l and F_l by three. The phase coefficient thus has leading term d_l A_(l-3) Im(C i^(l-3)), with C=e^(-i chi) beta0 conjugate(zeta) nonzero. One residue class modulo four has a fixed nonzero leading imaginary factor. The relative error tends to zero on that class. This proves infinitely many genuinely nonzero coefficients for every source phase; it does not rely on a sampled sign, finite tail cutoff, or numerical residual.

For any analytic positive-t arc through the seed, t(s)=kappa s^m+O(s^(m+1)) with finite m>=1 and kappa>0. Before order m the preceding inner induction gives finite field jets. Differentiating the exact outer R-root equation also gives finite outer-radius jets at those orders, because the new coefficient is divided only by constant alpha0. Parameter derivatives of R and the source phase are scalar and preserve finite support.

At order m, the inner boundary data are still finite. Subtracting kappa U_p leaves a field with finite incident and inner Dirichlet data, hence finite angular support. The entire outer equation is therefore precisely kappa U_p(b)+q_b h_m+G_m=0, with real unrestricted h_m and finite G_m. Multiplication by conjugate(q_b) and taking imaginary parts kills h_m without division by q_b. The remaining finite harmonic expression cannot cancel the proven infinite phase tail. This closes O3 without an assumed simple shell spectrum or a regular t-parameterized exact-state curve.

### 7. Primary-source arc selection and flat sequences — lines 226–241, 406

The primary source is Bierstone–Milman, *Semianalytic and subanalytic sets*, IHES 67 (1988), paper_id PMIHES_1988__67__5_0, DOI 10.1007/BF02699126, Theorem 0.2; no arXiv id. I read its definitions, full theorem statement, section 5 proof, and supporting normal-crossing argument in the permitted local full-text file.

Its hypotheses and conclusion agree with the submitted import: for a subanalytic subset X of a pure finite-dimensional real analytic manifold M and a compact K in M, finitely many analytic maps from R^m into M admit compact source sets whose images cover a neighborhood of K; each inverse image of X is a union of coordinate quadrants. A quadrant prescribes a zero, positive, or negative value for each coordinate. Semianalytic sets are locally given by finite Boolean combinations of real analytic sign conditions, and are locally projections of relatively compact semianalytic sets, hence subanalytic. Neither closedness of X nor smoothness of X is an extra hypothesis of this rectilinearization theorem.

The source proof resolves continuous subanalytic distance functions through an analytic proper parametrization and then transforms the resulting analytic functions to normal crossings. I checked the definitions of normal crossings and the supporting theorem/corollary, rather than inferring an arc theorem from a title or an author's verdict.

Here X is the exact set {integral Z^2=0,t>0} in the finite parameter chart. Its definition has two real analytic scalar conditions, so the hypotheses apply after elimination of the outer wall. A sequence in X approaching a seed has lifts in one of finitely many compact sets. Subsequence extraction gives a limiting lift and one fixed quadrant. The segment from the limiting lift toward any point in that quadrant stays in it for positive small s. Its analytic image is the desired exact-state arc. Positivity of its analytic t and t(0)=0 force a finite first nonzero order.

This also handles sequences whose t values are flatter than any power of their original approach parameter: the newly selected analytic arc need not be their original parameterization. No analytic-curve assumption was imposed on those sequences.

### 8. Compact lambda, actual topology, and original k,d — line 406 and statement

Since an accumulating positive-t exact zero would supply the prohibited arc, every seed has an exclusion neighborhood. The compact lambda cylinder has a finite cover by such neighborhoods; a sufficiently small tube around the seed set lies in their union. The scalar-root strips can be shrunk simultaneously. Norm equivalence on finite V_N translates the parameter neighborhood into the stated C2 bound; the outer C2 bound supplies pointwise containment in the root strip. These choices give delta_N uniformly in lambda, without a quantitative formula or an N-uniform claim.

Positive radial functions define embedded star-shaped ball-like materials. Smallness ensures the closure of A is inside B with positive separation, both whole boundaries and exteriors are connected, and there are no shared walls. The shell is fluid for the inner obstacle; the accessible common exterior is outside B. Every outer evaluation is within A's actual exterior. This bookkeeping does not require continuation of a B-field through B's material.

Finally y=k O^T x gives y3=k d dot x and Delta_x=k^2 Delta_y. The inverse similarity preserves nested balls, whole zero walls, and the outgoing condition with the original wavenumber k. The plane coefficient stays t. Restricting further to exact inner-barycenter centering only restricts the already excluded family.

## Findings and contribution boundary

First unsupported implication in the carrying argument: **none identified**. No mathematical repair is requested for these exact bytes. The finite-dimensional reduction, one-sided jet justification, and tail contradiction are all present in the submitted proof; the computations in this review check its algebra rather than supply missing carrying mathematics.

Two reading clarifications are nonblocking: the phrase about all l retains all indices even though seed resonant coefficients vanish, and analytic parameter charts at u endpoints use the extension already supplied by the source formulas. The effective model/effort attestation remains unavailable and must not be represented as verified metadata.

The local mechanism contribution is an exact elimination of arbitrary nearby smooth outer graphs followed by a first-activated-plane infinite-tail obstruction. This exceeds a finite-mode residual test. It still requires fixed finite inner degree N and the specified local source family. It establishes no general CB or SC theorem, no unrestricted-inner exclusion, no reachability statement at t=1, and no full post-chart forcing-cost or bounded real-wall-inverse estimate. There is no claimed new comparison with unreviewed historical results.

## Source and exposure record

Only the four frozen packet files, the two manifest-listed local primary-source files, and this role's own artifacts were read. The PDF was byte-hashed; mathematical source reading used the full extracted text, not a public query or an independently retrieved source.

| Primary file | SHA-256 |
| --- | --- |
| authors/C/downloads/Bierstone_Milman_1988.pdf | 86068c3ac3705b112ceae30e5bad401cc9bd02affa18eade7de4286231407c38 |
| authors/C/downloads/Bierstone_Milman_1988.txt | 740a6252efb6c14752ac8920dba19ed6d8cd11832f01bd083c77eacf863faead |

Text ranges read include lines 1–135, 225–274, 520–545, 590–735, and 775–1267: Definitions 2.1,3.1,4.2–4.3,5.4; Theorem 0.2; the relevant complement/distance facts; the normal-crossing theorem and proof; and the complete section 5 rectilinearization proof. These are reading ranges, not copied source attachments. No full public paper is included in this review packet.

Unavoidable historical labels exposed inside the authorized proof/binding include C095 lemma `an:cfie`, references to historical numerical enclosures and inverse/winding/interval material, the author-C source filenames, and the lead `RADIAL_DEPENDENCY_CHECK.md` path. The freeze metadata also says service_submitted=false and verdicts_included=false. I did not follow those historical paths, read their contents, or use these labels/metadata as evidence of mathematical truth. The public source's theorem labels and literature-history discussion likewise supply no verdict about this submission.

## Actual requests, computations, and reproducibility

All owned tool/process requests have returned. No author/reviewer descendants were launched. No proof-service, theorem-search, public-web, Goal, Git, account, configuration, installation, or source-assembly request was made. The initial tool-metadata inventory did not invoke any listed reasoning service. Hidden global queues are **UNKNOWN**.

Only small exact polynomial checks and byte checks were attempted. Python invocation returned exit 9009 without running the script. The first PowerShell checker returned exit 1 because PowerShell equates variable names `ab` and `Ab`; this reviewer-harness collision corrupted the polynomial stored for ab. Its initial code is retained unchanged. Renaming that local variable produced a successful exit-0 run with every exact identity and binding true. No candidate proof byte was changed, and this script correction is not a carrying mathematical patch.

Reproduce the successful computation from the generation workspace with:

    & ./results/c018_topology/T006/reviews/R1/exact_checks.ps1

The code reads only the four frozen packet files and two permitted primary-source files. It uses integer polynomial arithmetic; no parameter scan, floating-point scattering, optimization, or truncation certificate is involved. See `COMPUTATION_ATTEMPTS.json`, the retained initial/current scripts, `exact_checks.powershell.stdout.txt`, and `exact_checks.final_tool_response.json`. Those computations support the radial algebra and bindings only; the analytic proof assessment is the independent reconstruction above.

This is R1's first report. It is to remain unchanged if a later addendum is needed. `EVIDENCE.json`, `STATE_DELTA.json`, `DEPENDENCY_GRAPH.mmd`, and `CHECKSUMS.sha256` describe and bind this review packet. No other reviewer verdict or service acceptance is asserted or inherited.
