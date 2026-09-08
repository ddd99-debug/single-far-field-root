# Verification result: 20260908T153249Z_fe0fb81c94db

Terminal verdict: PROVED

This verdict is limited to the supplied synchronous second-radial theorem and the explicitly requested statements in main sections 3–9, together with the supplied fixed-screen thickening appendix. It is an independent mathematical proof audit, not a numerical or formal certificate. No project claim ledger or canonical state was changed.

RH_MODE: AUDIT_RH  
Contract: A_INDEPENDENT_RELAY_V1_20260908  
History visibility: supplied statement and full proof, local verifier contract/skills, independently retrieved primary sources.  
Model policy: gpt-6-astra / ultra; bounded appendix and higher-mode audits used the same required pair.

## Statement and hypotheses

Let k>0 and the coefficient-one plane incident wave p(x)=exp(ik d·x) be fixed. Let alpha and beta be the first two positive zeros of j_1, r_*=alpha/k, R_*=beta/k. Two nonparallel directions omega_1,omega_2 define geodesic disk windows of physical radius epsilon in S_R, with Im(conj(g_1)g_2) != 0 at R_*. Define kappa by 2|D|psi_0=1 on the unit disk, psi_0=0 off it, kappa=integral psi_0, and C_*=3/(4pi R_*^2), q=omega_1·omega_2. If (R(epsilon)-R_*)/epsilon^3 tends to a real s outside {0,-kappa C_*(1+q),-kappa C_*(1-q)}, prove a fixed direction theta_0 and h>0 with 0<r_*-h<r_*+h<R_* on which the exact screen field never vanishes for all sufficiently small epsilon; exclude every open zero-boundary domain containing B_(r_*-h) whose closure is in B_(r_*+h). Prove persistence for fixed-epsilon sufficiently thin smooth physical thickenings, chosen last. Also verify all sections 3–9: exact pole-removed finite equation through the second pole, strictly positive imaginary matrix part, uniform aperture moments, reflection-decoupled epsilon^5 third mode and epsilon^6 bright imaginary scale. Exceptional detunings and nonuniform moving walls remain outside exclusion. Full fixed-screen thickening appendix is part of proof, with no prior verdict as premise.

The two directions are fixed. Their independence supplies the rank-two bright plane and the local two-coordinate image used in the phase argument. The phase hypothesis supplies two real-linearly independent complex loads. Excluding all three displayed detunings is exactly what the limiting 3-by-3 inversion requires. The thickness parameter is chosen last.

## Proof audit

1. **Pole isolation.** The Bessel recurrence and the sign of j4(beta), combined with strict fixed-index radial eigenvalue monotonicity, isolate degree one at beta. The fixed-argument large-order bounds permit one radius interval avoiding all other denominators.

2. **Uniform regular inverse.** Removing gamma_R Pi1 before taking the aperture limit leaves an L2-bounded perturbation of the Laplace interface operator. The support estimate absorbs this perturbation uniformly. The displayed kernel coefficient agrees with the planar form of 2|D|.

3. **Exact finite equation.** Away from the pole, finite-rank elimination gives the system. At the pole, E* h=0 is the interior compatibility condition; the free degree-one solution has radial derivative E t. Matching its trace and derivative proves the same system there. With the specified first-entry-linear pairing, the conjugation in (4.5) is correct. The Hankel Wronskian makes Im M strictly positive, so the finite matrix is invertible even at the real exceptional detunings.

4. **Uniform aperture moments.** The coercive estimates give energy O(epsilon^3), L2 norm O(epsilon^2), and L1 norm O(epsilon^3). Geodesic rescaling, fractional-kernel error control, and the tail estimate identify the unique flat disk profile. Critical-index disk density follows by contraction and mollification. These facts apply to the smoothly convergent loads used in the main proof and give the regular Poisson limits in every compact C^m norm.

5. **Nondegenerate bright inversion.** The limiting eigenvalues are exactly the three values listed in section 6. The effective 2-by-2 load transformation is real and invertible. Its determinant multiplies Im(conj(g1)g2), preserving its nonvanishing. The exact resonant term and epsilon^3 regular remainder are then separated with the stated constants.

6. **Phase obstruction.** The degree-zero coefficient of tau is nonzero. If the phase bracket vanished identically, the open image of the two scalar products would force tau(mu) to be proportional to mu; analyticity and the degree-zero coefficient contradict this. One direction therefore has a phase residual bounded away from zero throughout a fixed small radial interval. The resonant term contributes exactly zero to that residual. Uniform convergence proves nonvanishing of the exact physical field along the interval.

7. **Arbitrary zero-boundary domains.** A radial path beginning in the inner ball must have a first exit from any proposed open domain before the outer radius. That exit is a boundary zero in the forbidden interval. This step uses no boundary smoothness, radial graph, or star-shapedness.

8. **Third mode.** Reflection gives exact odd/even block separation. Center-vanishing loads improve the energy scale to epsilon^5; the bounded regular perturbation contributes only epsilon^6. Disk first moments give the gradient-pairing formula and c5=2 kappa1 C*/R*^2>0. Complex bilinear symmetry and reflection give b5, and exact scalar inversion proves (8.5). At this scale the leading center loads vanish, so the earlier epsilon^3 residual cannot be reused.

9. **Bright radiation.** The imaginary outgoing DtN has a smooth positive kernel. Weak aperture measures with bounded total variation suffice for its quadratic limit by separable kernel approximation. Its two-point matrix is strictly positive: even degree-zero and degree-one coefficients exclude a nonzero null point-source combination. This gives the epsilon^6 imaginary scale on the bright plane, without locating a resonance from an insufficient real expansion.

10. **Full appendix.** The fixed-radius screen construction, first-pole profile, independent phase pair, and sequential vortex construction check. The explicit solid thickening has smooth one-sided boundary, stays close to the fixed screen, and has connected exterior. Logarithmic edge cutoffs, bounded truncation, and normal Hardy cutoffs prove both required energy-space convergence conditions. The exact outer-sphere DtN polynomial yields the uniform Garding estimate. Compactness, recovery tests, and uniqueness prove a uniform solution bound and strong H1 convergence. Interior estimates then give compact C^m convergence. The convergence argument itself does not require the enclosed ball to be nonresonant, once its screen solution exists, so main section 4 supplies the required resonant case.

11. **Physical persistence.** For each fixed epsilon, compact C0 convergence allows thickness small enough to preserve the positive minimum on the radial segment. The inner ball and segment stay in the connected exterior. The same first-exit argument therefore applies.

The full deduction records are in statement_checks.json, in proof order. No critical error or mathematical gap was found. First unsupported or false line within the audited theorem: none.

## Dependency and source audit

The mandatory arXiv theorem queries preceded web source verification. The returned snippets were compared in context; related results were not treated as matches to the exact named sources.

The spherical definitions and outgoing convention match [DLMF 10.47](https://dlmf.nist.gov/10.47). The recurrence and fixed-argument regime match [DLMF 10.51](https://dlmf.nist.gov/10.51) and [10.19](https://dlmf.nist.gov/10.19); the explicit series in [10.53](https://dlmf.nist.gov/10.53) also support the uniform adjacent-order estimates.

[Hunter's notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf) contain the cited harmonic analyticity and continuation facts, smooth-domain trace/compactness results, and elliptic estimates. Citation detail: 4.27–4.29 are the direct interior results; 4.30–4.31 assume zero Dirichlet data. They also give the needed local consequence after multiplying the solution difference by fixed compactly supported cutoffs. The audit checks that localization explicitly in reference_checks.json. Thus the numbering is imprecise but causes no theorem-hypothesis mismatch.

The proof of Proposition 1 on page 3 of the [Stefanov–Uhlmann manuscript](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) contains the stated Rellich/continuation implication. Its separate inverse-obstacle uniqueness conclusion is not imported.

[Chandler-Wilde–Hewett](https://arxiv.org/pdf/1407.6863), [Gadyl'shin's publication list](https://gadylshin.narod.ru/publications.html), and the [straight-neck resonator manuscript](https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf) are background only. Their settings are not substituted for the proof's curved apertures or physical thickenings.

## Scope limits

The exact matrix remains invertible at real exceptional detunings, but that fact alone does not supply the limiting inversions or phase obstruction there. The zero-detuning regime, both bright singular limits, and the dark resonance remain unresolved by this theorem. Nonuniform moving walls and a uniform thickness rate are not covered.

The unprovided companion REAL_SHAPE_PHASE_OBSTRUCTION.md is mentioned only in the out-of-scope discussion and is not a dependency of the verified theorem; this audit does not certify that separate result. No original equal-far-field pair has been constructed or excluded in full.

One first open arrow beyond the proved scope is: **derive the next nonzero aperture-moment and pole-shift terms that enter the actual real boundary-phase equation in the degenerate synchronous regimes.**

## Reproducibility

The existing prompt.md is the input packet and was left unchanged. Read statement_checks.json in order, then reference_checks.json and the raw retrieval logs. Recheck the analytic deductions above against the input; no numerical calculation is a premise.

verification.json is produced by the required write_verification_output tool after schema validation. STATE_DELTA.json describes this isolated audit only. DEPENDENCY_GRAPH.mmd records the proof dependencies. CHECKSUMS.sha256 covers the fixed audit artifacts and input packet; the native running log.md is excluded because it may still be written by the harness. Source retrieval format failures are retained in failed_checks.json and resolved by the corresponding primary HTML equations.

No interpreter, package, browser, runtime, environment, Git branch, canonical control file, other workspace, or Goal status was modified.

