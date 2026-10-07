# Verification result

Terminal verdict: **PROVED**

Run: `20260917T201201Z_0fcd19340048`  
RH_MODE: `AUDIT_RH`  
Allowed history: the current user statement and complete proof, including supplied F and N; no prior verification verdict or author history was used.  
Model policy: configured `gpt-6-astra` with `ultra` reasoning, inherited by both independent mathematical reviewers.

## Theorem and hypotheses

This audit accepts precisely clauses (A)-(D) of **Exact tuned actual-plane resonators and their complete target-wall test**, preserved in `statement.md`; the complete supplied request is in `prompt.md`.

The frequency k is any fixed positive real, d is a fixed unit direction, and the incident wave has coefficient one. The far field uses exp(ikr)/r and ordinary spherical area 4pi. The obstacle geometry, quantifiers over every sufficiently small positive epsilon, and the uniform real C1 graph neighborhood are unchanged.

## Dependencies and proof checks

1. **Cavity and geometry.** The normalization and half-mass are exact. The energy estimate excludes every angular degree l>=6; the five remaining determinant limits are all nonzero. This proves simplicity in the full angular space. The positive shield level is regular and compactly contained in its shell. Cap paths and the radial diffeomorphism preserve connected exteriors, smooth one-sided boundaries, containment and positive volume difference.
2. **Actual variational operator.** The fixed ambient zero-extension spaces have the stated weak-limit property and inclusion V_0 subset V_epsilon. The complete outgoing DtN is a compact perturbation of the coercive reference form. All low modes are retained; the large-degree tail is controlled, rather than truncated.
3. **Complement inverse and tuning.** Full cavity simplicity removes exactly the one-dimensional kernel. The compactness/coercivity contradiction gives the uniform inverse on W_epsilon; the small real geometry perturbation preserves it. The Schur complement satisfies the exact scaled-cavity limit uniformly in sigma. The real endpoint signs yield a tuning root for each small epsilon, and every such selection tends to zero.
4. **Physical plane excitation.** Bilinear symmetry is distinguished from Hermitian symmetry. The identities Im z=-k||f||_2^2 and ell(U)z=4pi f(-e) have the correct signs and normalizations. Physical uniqueness rules out z=0 for every admissible small real parameter, not just tuned roots. Direction maximization and rotation retain the same coefficient-one final plane and yield the claimed amplitude and far-field lower bounds.
5. **Limits and concentric endpoint.** Strong ambient H1 convergence supplies the full target trace and shell-mass limits. The proof correctly avoids concluding that unnormalized J tends to zero. The supplied two-sphere proof N uses an all-degree energy bound, a genuine finite-sum continuation, and actual plane asymptotics to exclude complete second-sphere vanishing. Rellich then excludes equality of the full far fields.
6. **Uniform nonround endpoint.** The positive subshell function is the simple first Dirichlet eigenfunction in the full space. Its second-eigenvalue gap persists under every sufficiently small C1 radial deformation by the min-max comparison. Any complete zero graph would make the actual field a complex constant times a real eigenfunction on the shell. Real-coefficient unique continuation would propagate that constant phase to infinity; the two plane-wave sequences force contradictory phases. Uniformity needs only the spectral gap and C1 distortion bounds, not uniform higher derivatives or a uniform scattering-decay constant.
7. **Foundation F.** The outgoing harmonic formula, B_l factorization, decaying DtN tail, strict positive imaginary multipliers, Fredholm alternative, connected-exterior uniqueness, fixed-domain regularity and far-field/Rellich map were reconstructed directly. No historical verdict was used as a premise.

Detailed textual-order records are in `audit_checks.json` and the memory snapshots. The two independent reviews support checking coverage; their agreement is not itself proof evidence.

## Exact computation and references

`arithmetic_check.py` ran successfully under the explicitly allowed installed Python. It uses exact fractions only. All coefficients and bounds match the supplied arithmetic, including 723299/625 and 159/400. Its raw output is in `arithmetic_check.log`. The PDE and infinite-angular-degree conclusions were checked by reasoning, not inferred from this finite computation.

The required native arXiv theorem search was performed first. Its five results did not match the cited Arsen'ev theorem and were not used. Built-in web search then located the [primary paper](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&paperid=592&what=fullteng). The paper's nested exterior domains, boundary-surface convergence, simple cavity eigenvalue and real-energy tuning support the stated background comparison. Its angular normalization and conclusion differ from this submission's; the proof expressly does not import the theorem. Raw retrieval output is retained in `reference_search_raw.json`.

## Findings and scope limitations

Critical errors: none.  
Gaps: none.  
First unsupported or false line within (A)-(D): none.

The historical “appended proof B” label points to the supplied D proof and causes no missing dependency. The earlier deferred F, N and reference checks were discharged before verdict synthesis.

This is an independent scoped mathematical proof audit, not a Lean certificate or a canonical project-state promotion. It establishes neither an original same-data counterpair nor full-class uniqueness. It makes no claim that J tends to zero, that the limiting shield is admissible, or that the original inverse-scattering alternative is resolved. No control files, branches, other workspaces or Goal status were modified.

## Reproducibility

From this verification workspace, run:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260917T201201Z_0fcd19340048/arithmetic_check.py'
```

Reconstruct the mathematical checks in their logged textual order using `prompt.md`, the statement records and reference records. The final JSON was schema-validated and written through `write_verification_output`. `CHECKSUMS.sha256` records the static input and produced artifacts; the runtime's still-growing `log.md` is intentionally excluded.

