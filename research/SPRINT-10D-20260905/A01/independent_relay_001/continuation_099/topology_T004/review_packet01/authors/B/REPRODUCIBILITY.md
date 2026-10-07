# B reproducibility and read bindings

Terminal verdict: CHECKPOINT. Evidence grade: AUTHOR_RESEARCH. No numerical scattering, modal truncation, verifier or formalization certificate is claimed.

## Mathematical reconstruction

1. Read RESULT.md and CONTRIBUTION_CORRECTION_01.md. The exact C089 attachment, Appendix A2–A3, supplies optical/chord antecedents and precludes treating the single-sided obstruction as a fresh carrying contribution.
2. Use REAL_PAIR_AND_FIELDS.md and SCOPED_STATEMENT_V1.md to fix the actual triaxial inner geometry, normals, unit incident plane, outgoing solver, real controls, and far-field normalization. Read SCOPED_PROOF_V1.md for the complete real adjoint, pure-Green source annihilator, actual residual chord, joint moment and parallel-wall scalar test. No finite modal reduction is involved.
3. Reproduce PARALLEL_WALL_SECOND_PHASE.md by differentiating the actual collar Helmholtz equation at the inner wall. In Eq(1), the imaginary cubic coefficient is positive one third times Im(conj(a) Delta_Sigma a): the conjugate cubic products have coefficients 1/6 and 1/2. Pair its operator A with a real h to obtain the positive outgoing radiation form. This yields injectivity, not surjectivity for the actual right side of Eq(5).
4. Reproduce UNIT_STEP_GEOMETRY_CHECK.md by substituting the explicitly conditional uniform C1 expansions into the two finite graph maps. The parallel outer normal equals the inner normal exactly. The signed gap is -H delta^2/2+O(delta^3); uniform strict convexity makes it negative for small delta. Fixed damping below one restores a positive leading gap. No existence or convergence conclusion follows.
5. PROOF.md retains earlier remote-wall and smooth q-zero diagnostics at their original scopes. Analytic/weighted spaces must be handled with their actual dual norms. Pointwise q zeros retain the full complex source equation and cannot be discarded by phase division.

The first open arrow is completion of the actual real second-phase correction after source-moment compensation, with controlled nonlinear geometry and a distinct positive-gap endpoint. None of the steps above proves that arrow or CB/SC.

## Byte and provenance checks

Run the following from the generation workspace, using the existing PowerShell installation:

```powershell
& ./results/c018_topology/T004/authors/B/VERIFY_BINDINGS.ps1
```

The script checks READ_MANIFEST.jsonl and the author-directory CHECKSUMS.sha256 without writing files or using a network. It checks the root increment hashes for the three used PRE-N2/C089 source files. All resolved paths must remain within this workspace. A mismatch for a mutable lead note is an exposure-snapshot mismatch, not evidence that an immutable mathematical input changed. The successful local run is recorded in INTEGRITY_RUN.json; CHECKSUMS.sha256 is then regenerated to include that run. The checksum manifest excludes only itself.

READ_SOURCES.json states which source sections were actually read. READ_MANIFEST.jsonl records hashes observed at closeout, not invented earlier timestamps. Whole-file hashing is not a claim of whole-file reading. Downloaded PDFs were extracted using the existing pdftotext utility; the stated portions of the text, not the complete PDF layout, were read. Their URLs are in DEPENDENCY_SCOPE.md. The PDFs and extracted text are preserved, so reconstruction requires no new download or installation.

The first native search and public-web tool results remain in the session's actual tool transcript; no reconstructed raw output is passed off as a verbatim log. The available complete second native result is preserved in SEARCH_02_RAW.json. Searches supplied no carrying theorem. TOOL_REQUEST_STATUS.md and FINAL_CONTROL_STATE.json record returned requests and the absence of owned pending work.
