# Verification result

Run: `20260917T190308Z_c30c32f81f82`  
RH_MODE: `AUDIT_RH`  
Terminal verdict: **PROVED**, restricted to the exact selected statement (A)–(C).  
Verification JSON verdict: `correct`.

## Statement and hypotheses

The submitted theorem fixes the original positive frequency k, focal half-distance c, direction d, and coefficient-one plane wave. It asserts (A) actual-scattering nonattainment of a whole second confocal zero wall for every allowed disjoint common obstacle with connected exteriors; (B) existence, for any a>1, of consecutive b,h giving a sign-changing eigenfield in the whole-wall trace kernel of the full connected-cavity eigenspace; and (C) admissibility and strict positive residual for every stated positive analytic aperture.

The checked proof is the user-supplied complete Appendix F followed by sections 1–7 and the repeated main selected theorem. No historical correctness verdict or omitted parent proof is a premise. The entire full-space angular basis and actual scattering exteriors are preserved.

## Dependencies and proof audit

Appendix F supplies a valid fixed-obstacle outgoing construction. Its explicit Hankel formula, uniform large-order estimate, Wronskian, weighted DtN compactness, Fredholm argument, boundary regularity and outgoing expansion justify actual existence, uniqueness, uniform directional O(1/r) scattering and Rellich. The unused local analytic-dependence assertions were checked too.

For (A), coordinate differentiation gives the exact operator and the complete rotation-diagonal angular basis. Both whole-wall zeros give zero endpoints for every radial coefficient. The radial energy identity eliminates every eigenvalue above q²b², leaving an exact finite sum. Removing the radial first derivative gives the stated integrable potential; its energy estimate bounds every radial solution by O(1/xi). The finite field exists on the actual connected exterior because the excluded focal segment lies inside the inner obstacle. Unique continuation therefore contradicts the nondecaying prescribed plane wave. Rellich and the larger exterior's connectedness convert far-field equality into the forbidden whole-wall zero. Continuity gives the positive surface integral.

For (B), the exact real initial conditions give a nontrivial radial solution. Uniqueness proves all zeros simple; the displayed Prüfer derivative forces infinitely many later zeros. The first two define b,h without numerical approximation. The smooth product field belongs to the full Dirichlet eigenspace and vanishes on the entire middle wall. Its sign change, together with positivity of absolute-value lowest-eigenfunction minimizers, establishes that k² is excited.

For (C), the positive-level boundary remains away from both end surfaces. Its only possible angular critical points are the poles; the south-axis critical value is excluded by the epsilon bound, and the north pole has zero level. The boundary is thus a compact regular real-analytic hypersurface. Monotone northward paths establish both actual exteriors' connectedness. The coordinate norm and volume formulas prove fixed support and fixed positive volume difference. Part (A) applies to every allowed positive epsilon.

The 16 sequential records and two external-reference records are included as JSON snapshots. Independent bounded audits of Appendix F and sections 1–6 are included as separate notes; their reconstructed arguments were reconciled with the root's sequential check.

## External references

The required full-statement arXiv theorem searches ran first. Their six returned statements did not match the cited formulas. The web fallback recovered the named primary sources, so these search misses are not missing mathematical evidence.

The coordinate Laplacian and separated equations agree with [DLMF 30.13](https://dlmf.nist.gov/30.13). The shift is Lambda=lambda_D+q². The first-derivative removal agrees with [Dunster v3, equations (1.1), (1.20), (2.1)](https://arxiv.org/pdf/1601.00699v3). No large-frequency or bounded-order asymptotic theorem is imported.

Two editorial observations do not affect a mathematical inference: section 2's angular DLMF pointer should be E10, with E9 its radial counterpart; Appendix F's optional amplitude-identity pointer is stale, but its Wronskian proof is supplied and sufficient. Section 7 already lists both E9 and E10 and disclaims reliance on the amplitude alternative.

## Findings and first open implication

Critical mathematical errors: none.  
Proof gaps: none.  
First unproved or false line within the exact selected theorem: none identified.

Exactly one out-of-scope first open arrow is recorded: **arbitrary nonconfocal whole-wall zero → separated radial coefficients with a common endpoint r_j(b)=0**. The present proof does not establish that arrow. This is not an unfinished condition of the selected theorem.

## Scope limitations

This result does not establish full original uniqueness, an original counterpair, a uniform positive residual bound over C, the actual resonant limit, or actual excitation of the auxiliary cavity eigenfield. No canonical control file, claim ledger, Git branch, other workspace, device, runtime or Goal was changed.

## Reproduction and validation

Follow the supplied proof in textual order using `sequential_checks.json`, the two independent audit notes and `reference_checks.json`. Recompute the displayed Laplacian, radial energy identity, first-derivative removal, Prüfer derivative and regular-level gradient. These are analytic checks, not numerical certificates.

The final JSON was schema-validated and written by the required `write_verification_output` tool. Run `check_artifacts.ps1` with the installed PowerShell to check the local report invariants and SHA-256 manifest. `validation_log.json` records artifact checks; no package installation is required.

