# Verification result

Terminal verdict: **PROVED**

Run: `20260908T155014Z_10ca7e5c5c56`  
RH_MODE: `AUDIT_RH`  
History visibility: the current submitted proof, all of its appended mathematical dependencies, and the isolated verification tooling. Earlier candidate labels and historical verdicts were not used as evidence.  
Model policy: `gpt-6-astra`, reasoning effort `ultra`, verified in the local configuration and explicitly selected for both independent helpers.

## Theorem and hypotheses

The exact statement is preserved in [STATEMENT.md](STATEMENT.md). The audited conclusion is the uniform small-aperture exclusion of every open whole-zero-boundary domain sandwiched between two fixed balls around the first degree-one radial zero, under detuning `R_epsilon-R_*=o(epsilon^3)` and bounded exact effective amplitude. The incident wave remains the originally fixed coefficient-one plane wave. The window centers are nonparallel, and their closed-sphere normal data have nonzero imaginary cross product.

The statement includes sufficiently thin smooth physical thickenings for each fixed epsilon, with thickness chosen last. It also includes the explicitly verified noncritical epsilon^5 regimes and the exact pole.

## Verification and dependency reconstruction

The primary audit read the main proof in its stated order, then Appendix I, Appendix II, the physical screen/thickening appendix, and the source audit. There are 34 root section records plus a final dependency-closure record. An independent physical-foundations helper contributed 18 further section checks. The other independent helper checked the entire finite-jet classification and reported its detailed deductions. Neither helper's agreement substituted for mathematical reconstruction.

### 1. Limiting matched field

The pole-removed equation is exact, including at the pole. The simple degree-one zero gives `sigma_R=(R-R_*)+O((R-R_*)^2)`. Therefore every subsequential limit of bounded effective vectors satisfies `V(V^T t_0-g)=0`. Injectivity of the two-column matrix over the complex numbers gives `V^T t_0=g`.

The two independent complex center values force independent real and imaginary coefficient vectors for the limiting degree-one field. Both centers are away from its two polar zeros. These are exactly the hypotheses needed later; they are not genericity assumptions.

### 2. Nonzero normalized finite jet

The Wronskian gives a nonzero degree-zero coefficient of the closed-sphere derivative. Subtracting a degree-one load cannot make the resulting analytic function vanish identically. Compactness of the bounded coefficient ball yields a common finite derivative order J and a uniform lower bound for some center derivative.

The scale L is at least a positive constant times epsilon^J. Rescaled Taylor coefficients are bounded with maximum modulus one, and the remainder converges in every fixed smooth norm. The normalized loads therefore have nonzero polynomial subsequential limits.

Uniform regular-operator coercivity gives the normalized supported disk H^(1/2) bound. The exact fractional form passes to the limiting equation `2|D|H_i=P_i`. If all moments through degree J vanished, pairing with the polynomial loads would contradict the strictly positive disk energy. This proves the finite moment lower bound used to define M.

After normalization by `a=epsilon^3 L M`, the source functional equals a bounded finite jet coefficient vector plus an O(epsilon) remainder in the dual C^(J+1) norm. The coefficient maximum remains one. Independence of derivative evaluations at distinct points makes every limit nonzero. No total-variation bound for this normalized distribution is needed.

### 3. Finite-jet phase theorem

Appendix I's harmonic reduction was verified with its positive source-evaluation derivative convention. The adjacent-degree factors A_l and B_l have the stated positive limiting constants after normalization.

The diagonal reproducing-kernel calculation gives a strictly positive leading norm for every nonzero top jet. The mixed top orders differ by one, so their circle integral vanishes by parity. Off-diagonal terms are smaller by l^(-1/2); antipodal points are handled by exact even/odd pushforward identities. These computations prove the separation lemma without assuming away cancellation.

The local distributional equations then eliminate every off-polar jet. At a polar point, the polynomial equations give precisely the real polynomial Laplacians of the stated dipole. The chart Laplacian recurrence and direct kernel test have consistent signs. The genuine polar exception cannot occur at the matched window centers.

### 4. Uniform annulus and arbitrary open domains

The regular Poisson kernels and their derivatives are smooth in R on each fixed inner compact ball. The dual C^(J+1) bound therefore yields convergence of every fixed field derivative.

The relevant compact set is the joint subsequential limit set of the actual effective-vector and normalized source coefficients. Every point of this set gives a nonzero phase residual. Compactness supplies a positive lower bound on its sphere sup norm. A uniform radial derivative bound then gives one h for all sufficiently small epsilon, while the selected direction may depend on epsilon.

The exact resonant factor j1(kr) is real, so its contribution to the phase residual is identically zero. The selected radial segment is therefore free of zeros of the exact field. Every open domain satisfying the two ball inclusions has a first boundary exit along this ray, contradicting its whole-zero-boundary condition. Neither smoothness nor a radial-graph representation of the domain is required.

### 5. Pole and physical foundations

Appendix II's radial eigenvalue comparison and explicit low-degree recurrence isolate the second degree-one pole. Its regular operator has a uniform L2-bounded remainder relative to the Laplace interface form. The displayed interior field has exactly the required trace and normal derivative at the pole. The sign identity `a(v,v)=conjugate(c*Mc)` and positive imaginary exterior DtN multipliers prove matrix invertibility.

Reflection gives exact planar/normal block separation. Linear disk loads yield the epsilon^5 normal coefficient c5>0 and finite b5. Hence noncritical finite epsilon^5 detunings, including R=R_*, have bounded effective vectors and satisfy the main hypotheses.

The physical appendix explicitly constructs smooth obstacle neighborhoods with connected exterior. Logarithmic edge cutoffs and normal Hardy cutoffs prove recovery in the screen energy space. The exact outgoing sphere DtN yields an obstacle-independent Gårding inequality. Compactness, recovery of test functions, and uniqueness give strong H1 convergence, then interior C^m convergence.

This fixed-screen argument uses screen existence and uniqueness, not nonresonance of the interior ball. Appendix II supplies the compatible solution at R=R_*, so the thickening conclusion also holds there. For each fixed epsilon a positive minimum on the selected segment is preserved by a sufficiently small thickness.

## External references

The required arXiv searches were performed before built-in web search. Related but nonmatching theorem hits were rejected as substitutes; their raw results are preserved. The stated spherical conventions and recurrences agree with [DLMF 10.47](https://dlmf.nist.gov/10.47) and [10.51](https://dlmf.nist.gov/10.51), while the fixed-argument large-order regime agrees with [10.19(i)](https://dlmf.nist.gov/10.19).

The cited [Hunter notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf) provide harmonic analyticity/continuation and the classical Sobolev/elliptic facts. Theorems 4.30–4.31 are boundary estimates; applying them to a smooth compactly supported cutoff and bootstrapping gives the interior consequence used in the proof. This specialization has valid hypotheses and imposes no boundary condition on the original local field.

The [Stefanov–Uhlmann passage](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) confirms the stated Rellich/continuation implication. The planar-screen and resonator references remain contextual; their hypotheses are not substituted for the curved-screen or thickening arguments. See [REFERENCE_CHECKS.md](REFERENCE_CHECKS.md) for source-by-source findings.

## Errors, gaps, and scope

Critical errors: none.  
Gaps: none.  
First unproved or false line within the declared theorem: none found.

This is a scoped informal mathematical proof audit, not a numerical certificate or a Lean build. It does not prove an unbounded-amplitude extension, a moving-outer-wall expansion, exclusion of non-sandwiched zero domains, or the original unrestricted obstacle problem. No canonical control state, claim ledger, branch, Goal status, or B workspace was changed.

## Reproducibility and artifacts

1. Read the runner-preserved complete submission in [prompt.md](prompt.md) against [STATEMENT.md](STATEMENT.md). The input is included in the checksum manifest and was not edited.
2. Follow the textual-order deductions in [sequential_checks.json](sequential_checks.json), supplemented by the independent physical audit in [helpers/physical_foundations_audit.json](helpers/physical_foundations_audit.json).
3. Follow [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd) and the primary-source checks. The raw arXiv and web retrieval record is [reference_retrieval_log.json](reference_retrieval_log.json).
4. The persistent channels are under `memory/20260908T155014Z_10ca7e5c5c56/`; their final snapshots are copied into this result directory.
5. The final strict payload is [verification.json](verification.json), validated with the configured validation tool and written using `write_verification_output`. [STATE_DELTA.json](STATE_DELTA.json) records the audit scope without a canonical promotion.
6. Check artifact integrity against `CHECKSUMS.sha256`; it covers every stable result file except the checksum manifest itself. The runner-owned `log.md` is live and locked while this worker runs, so it remains untouched and is excluded from the manifest. The rejected first manifest is preserved as `CHECKSUMS.rejected_attempt1.sha256`.

There are no mathematical computational claims, executable simulations, numerical roots, or formal proof artifacts in this audit.
