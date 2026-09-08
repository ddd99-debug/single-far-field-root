# Source and dependency audit

The complete c006 circulation statement and proof were read before selecting this route. Their physical hypotheses are not replaced by the auxiliary eigenproblem. The old pure-angular torus diagnostic was found and read, and is explicitly credited in PROOF.md section 11. Input hashes are in INPUT_MANIFEST.json.

The primary regularity source actually accessed is [R. E. Showalter, Hilbert Space Methods for Partial Differential Equations, Chapter III](https://www.maths.tcd.ie/EMIS/journals/EJDE/Monographs/01/chpt3.pdf). Theorem 6.4, printed p. 82, gives H^2 Dirichlet regularity; Theorem 6.5, printed p. 83, gives higher regularity for smooth boundary and coefficients. Only this smooth-boundary regularity input is imported. The uniform perturbation estimate is proved by absorption in PROOF.md section 5.

Web access initially returned the PDF, but subsequent source find/open calls failed or timed out. Direct urllib access with the existing bundled Python then succeeded: 213481 bytes, 35 pages, SHA256 5b0fe8c4e1307e66436d802687bce6378c549919cb33642edd20f1c9341c463d. The relevant theorem pages were read in memory. The PDF and full extracted paper text are not published. SOURCE_ACCESS.json records the actual successful access.

The first local extraction used the Rethlas Python and failed because pypdf was absent there. SOURCE_ACCESS_FAILURE.txt preserves that real failure. No package was installed. The successful executable was C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -X utf8. Its existing pypdf was used by the unchanged read_source.py.

The proof also states the exact standard uses of the compact self-adjoint spectral theorem, min-max, compact Sobolev embedding, smooth elliptic regularity, and the real strong minimum/Hopf principles. The spectral isolation, perturbation projection, preservation of the double eigenvalue, whole-collar zero exclusion, winding, and symmetry arguments are given in full. There is no citation to a prior PASS, finite numerical spectrum, numerical Hopf bound, or complex Hopf principle.

A narrow exploratory search also returned the publisher entry for [Morrey–Nirenberg (1957)](https://doi.org/10.1002/cpa.3160100204). Its full analytic-boundary theorem was not read in this subtask and is not imported. No extension of the eigenfunction across its boundary is asserted in STATEMENT.md. Interior analyticity is proved by the harmonic lift.

No numerical computation or finite-mode truncation supports the new theorem. No native verification or Lean run was performed by this subagent.
