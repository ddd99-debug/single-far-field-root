# Scoped proof verification

Terminal verdict: PROVED

This verdict applies only to the conditional theorem in [prompt.md](prompt.md). The native verifier result is `correct`, with zero critical errors and zero gaps. See [verification.json](verification.json).

RH_MODE = AUDIT_RH. Allowed history: the supplied statement/proof, verification instructions and configuration, and mathematical primary sources. Root and supplementary mathematical review used the configured/requested gpt-6-astra with ultra reasoning. This report is an independent scoped audit; it does not promote canonical project claims.

**Theorem and hypotheses.** Under the exact k, measure, approximation, and radial-derivative hypotheses in the input, the annular principal eigenspace is one-dimensional at k², the physical far-field difference has distributional kernel span_C{g0}, and no positive trace coercivity constant survives the stated class of finite spectral exceptions. The exact input, including all quantifiers and scope text, is retained in prompt.md.

**Dependencies.** The proof uses smooth-domain elliptic regularity, analytic unique continuation, Fourier-transform injectivity for compactly supported distributions, the exterior radiating direct problem, Rellich uniqueness, and lossless scattering unitarity. The latter paper imports were verified through arXiv theorem search followed by web fallback and direct inspection of the published primary source. They require no nonresonance assumption for the exterior problem. The exact reference comparisons are in audit_memory/reference_checks.jsonl.

**Sequential reconstruction.** The following items are in the proof's textual order. Earlier pending-reference labels in raw memory record the order of work; both explicit imports were subsequently matched and applied successfully.

**Statement: hypotheses and scope.**

1. All three conclusions are conditional on the stated zero-band hypotheses.
2. The assertion about the concrete T1 input is a declared upstream dependency, not a request to rerun its grid computation.
3. No general obstacle-pair or single-plane-wave uniqueness theorem is being asserted.

**Dependencies and conventions.**

1. Antipodality yields real V since complex conjugation is equivalent to replacing omega by -omega.
2. For finite-order g, x differentiation of the smooth kernel is legitimate; Helmholtz follows from |omega|=1. Real analyticity follows also from the compactly supported ambient distribution Fourier transform.
3. The boundary trace is smooth for each distributional incidence. Continuous direct solution and the smooth plane-wave kernel justify its distributional superposition.
4. Entire outgoing uniqueness: integration by parts on a ball for an entire solution has real volume side, so the limiting imaginary boundary flux is k times its far-field squared norm; Rellich and unique continuation force zero.
5. Angular injectivity uses compact support of the pushed-forward distribution (hence temperedness), Fourier injectivity, and surjectivity of ambient restriction to C-infinity(S2) through a tubular extension with compact cutoff.
6. Physical uniqueness, Rellich, boundary regularity, smooth angular kernel, and normalization/unitarity remain to be checked against the stated primary source.

**1. Geometry and the sign of the annular field.**

1. V is real by antipodal invariance and analytic by finite exponential summation; each summand satisfies (Delta_y+1)V=0.
2. sin(1/4)>=1/4-(1/4)^3/6=95/384; all four band endpoints lie in (0,7), and 95/2688>1/32>1/50.
3. The four sinc endpoint signs alternate +,-,-,+; the uniform error preserves them.
4. Continuity gives a zero in each open band; the strict derivative sign gives uniqueness and an everywhere nonzero radial derivative.
5. The analytic implicit-function theorem on sphere charts applies, and uniqueness identifies overlap definitions.
6. Positive bounded radial graphs give smooth embedded boundary surfaces and open bounded star-shaped interiors containing a neighborhood of 0.
7. r1<pi+1/4<2pi-1/4<r2 ensures strict closure containment; outward radial paths give connected exteriors.
8. The map (theta,t) -> k^(-1)[(1-t)r1(theta)+t r2(theta)]theta is a smooth diffeomorphism from S2 x (0,1) to C.
9. On the middle interval, sin r<=-sin(1/4) and r<7 imply sinc(r)<-1/32, hence V<0.
10. Monotonicity gives V<0 from r1 to the first band's upper endpoint and from the second band's lower endpoint to r2; these intervals cover the rest of C.
11. phi=-V(kx) is strictly positive inside and zero on both boundary components; the nonzero radial derivative forces nonzero gradient, which is normal because its tangential derivative vanishes.

**2. The exact principal eigenspace.**

1. For compactly supported complex eta, expanding grad(phi eta/phi) and integrating the mixed terms yields the displayed real ground-state identity using Delta phi=-k^2 phi.
2. phi>0 on the compact support justifies the quotient. Density and continuity of the quadratic form extend nonnegativity to H0^1(C), without claiming a boundary quotient identity for arbitrary H0^1 functions.
3. phi is a nonzero H0^1 function and its weak equation gives Rayleigh quotient k^2; hence the first Dirichlet eigenvalue equals k^2 and the shifted spectrum has no negative values.
4. On this bounded smooth domain, homogeneous Dirichlet eigenfunction regularity yields z smooth up to the boundary.
5. In boundary normal coordinates each zero-trace smooth function factors as t times a smooth function by integrating its t derivative; phi's factor is nonzero on a collar after shrinking it.
6. Thus q=z/phi and its derivatives extend smoothly to the whole compact closure.
7. phi^2 grad q=phi grad z-z grad phi, so its divergence is zero from the two Helmholtz equations.
8. Integration against conjugate(q) yields the nonnegative integral of phi^2|grad q|^2; the boundary integral is zero because q and its normal derivative are bounded and phi=0.
9. Interior positivity forces grad q=0; connectedness forces q constant over C, proving complex one-dimensionality.

**3. Classification of the full physical distributional difference kernel.**

1. The difference of scattered fields is outgoing on G_D2 and has zero full far field; Rellich and connectedness give equality there.
2. The incidences are identical, so the total fields also agree on G_D2.
3. U_D1,g is smooth throughout a neighborhood of the outer boundary and smooth to its own inner Dirichlet boundary; the exterior equality transfers the zero trace from U_D2,g to the outer boundary.
4. Its restriction to the bounded smooth annulus therefore lies in H0^1(C) and solves the k^2 eigenproblem.
5. Simplicity gives U_D1,g=cV(kx) on C, with the minus sign of phi absorbed in c.
6. Both sides solve Helmholtz on connected G_D1; unique continuation propagates the equality.
7. cV(kx)-v_g is entire and equals the outgoing scattered field outside D1; entire-outgoing uniqueness forces it to vanish globally.
8. Fourier/angular injectivity gives g=cg0.
9. Conversely V(kx) vanishes on both obstacle boundaries; the zero scattered field is the unique physical solution, so both far fields kill g0.
10. A nonzero atomic positive measure is not an L2 surface density. Support at at least two positive-mass atoms prevents a nonzero multiple from being any single delta_d; the stated exclusions follow.

**4. H annihilates the standing distribution.**

1. For alpha=k/(2pi), S*=I-i alpha F* under the inner-product convention. S*S-I=i alpha(F-F*)+alpha^2 F*F is smoothing, as is SS*-I.
2. An L2-zero smoothing operator has identically zero smooth kernel, since it annihilates every smooth density; thus the operator identities extend to distributions.
3. Fg0=0 gives Sg0=g0. Applying the extended S* identity gives S*g0=g0, hence F*g0=0 and Hg0=0.
4. H is self-adjoint; its nonzero eigenvalues are real and any corresponding L2 eigenfunction is smooth from psi=lambda^(-1)Hpsi.
5. For the Hermitian kernel h, the distributional identity integral(Hg0)conjugate(psi)=<g0,conjugate(Hpsi)> follows by pairing h and then integrating; this equals lambda<g0,conjugate(psi)>.
6. lambda nonzero and Hg0=0 imply equation (3). It is a summed angular cancellation, not pointwise vanishing at individual atoms.

**5. Actual spectral-exception obstruction.**

1. r1>pi-1/4>1 places the radius-1/k ball strictly inside D1.
2. At |kx|=1, the error assumption gives V(kx)>sin(1)-1/50; sin(1)>=1-1/6=5/6 yields the lower bound 61/75>0. The trace norm is therefore strictly positive.
3. Algebraic span means each vector of E is a finite linear combination of nonzero eigenmodes. Orthonormalizing its finite basis preserves smoothness and the cancellation equation (3).
4. Positive sphere bump regularizations of each atom, weighted by its mass, give smooth g_epsilon with total mass one and distributional convergence to g0; existence requires no additional hypothesis.
5. Projection coefficients integral g_epsilon conjugate(psi_j) tend to <g0,conjugate(psi_j)>=0; the finite smooth projection tends to zero in C-infinity.
6. f_epsilon is L2, orthogonal to E, converges distributionally to g0, and has uniformly bounded total variation as a signed/complex measure because the projection tends to zero in a finite-dimensional smooth space.
7. For a smooth compact kernel, weak convergence of measures with uniformly bounded variation yields convergence of the images in every C^m norm (uniformly over the compact parameter family of kernel derivatives). Thus Hf_epsilon tends to Hg0=0 in C-infinity.
8. With the linear-first L2 convention, |<Hf_epsilon,f_epsilon>|<=||Hf_epsilon||_infinity ||f_epsilon||_TV, which tends to zero. No L2 norm bound on f_epsilon is assumed.
9. The same smooth-kernel argument for the boundary Herglotz trace gives C-infinity, hence L2 convergence to the nonzero trace of vg0.
10. The assumed fixed-c inequality applies to every f_epsilon. Its limiting left side is zero and right side strictly positive, a contradiction.
11. This concerns only exception spaces within the span of nonzero H eigenmodes. No claim is made about arbitrary finite-dimensional PDE exception spaces or the spectral space of H-A*A.

**6. Exact application and scope boundary.**

1. All steps establishing assertions 1-3 use the explicitly assumed approximation and derivative bounds and never the numerical construction M=N=2048.
2. The T1 hash and claimed prior response are provenance assertions for an accepted upstream input. This audit does not independently authenticate or re-establish them; they do not enter the conditional deduction.
3. The discussion of more general obstacle pairs is a limitation, not a proved claim about arbitrary pairs.
4. The full arbitrary-obstacle single-plane-wave problem is expressly unresolved and receives no status promotion.
5. Hypotheses are used as follows: k>0 in scaling and outgoing uniqueness; antipodality for the real sign argument; finite atomicity for analyticity and L2/single-delta exclusions; positivity for genuine nonzero support masses and positive bounded approximations; error and derivative bounds for geometry and sign; two atoms for the delta exclusion; the spectral restriction on E for distributional orthogonality. Probability normalization fixes the intended incidence and its approximations; weakening it is not needed or silently asserted.

**Supplementary independent check.** A helper independently reconstructed Sections 4-5 under their explicitly scoped preceding inputs and returned no errors or gaps. Its concrete check of the quadratic form was |<Hf_epsilon,f_epsilon>| <= ||Hf_epsilon||_infinity ||f_epsilon||_TV -> 0. Acceptance rests on the reconstructed deductions and matched sources, not agreement between reviewers.

**First unproved or false line.** None within the conditional deductions proving assertions 1-3. The separately reported T1 hash and prior acceptance are upstream provenance supplied by the user; this run does not independently authenticate that certificate or reproduce the grid estimate.

**Scope limitations.** No theorem for arbitrary obstacle pairs or the original fixed-single-plane-wave problem is proved. No claim about an arbitrary finite-dimensional exception space, or the spectrum of H-A*A, is substituted for the stated restriction on E. No formal proof or numerical certificate is asserted. No canonical control file, branch, other workspace, or Goal state was changed.

**Reproducibility.** Read prompt.md and the sequential records in audit_memory/statement_checks.jsonl, then compare the primary-source statements and constants using REFERENCES.md and the archived source files. Run verify_artifacts.ps1 in this result directory to check the recorded SHA256 manifest and JSON verdict invariant. The manifest intentionally excludes the live log.md and itself; raw runtime activity remains in log.md, while the stable audit records are included in audit_memory. This is an analytic verification, so there is no numerical computation or mathematical source-code certificate to rerun.
