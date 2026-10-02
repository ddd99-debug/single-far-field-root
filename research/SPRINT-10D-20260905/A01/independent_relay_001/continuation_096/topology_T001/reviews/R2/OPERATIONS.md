# R2 operational record

Only the assigned frozen statement/proof/binding files, problem statement, permitted primary source files, and the SC source-location/hash binding were read. No other review or verification result was consulted. Mathematical findings are separately recorded as role R2 native-memory appends.

## Artifact operations

1. Created this role directory and copied submission01 STATEMENT.md, PROOF.md, BINDING.json byte-for-byte to `frozen/`.
2. After the explicit supplemental assignment, copied submission02_SC STATEMENT.md, PROOF.md, BINDING.json byte-for-byte to `frozen_SC/`.
3. Independently hashed both frozen submissions and the consulted source originals. No REQUEST payload, prior response, or author verdict was used.
4. Read the primary extracted source statements and relevant proofs. Viewed the existing GL86 assumption/theorem page images. Rendered four additional GL86 proof pages and two Kirsch pages from the primary local PDFs into this role directory.
5. Wrote REPORT.md and the independent SC_REPORT.md, plus machine-readable role status, dependency graph, and bindings. No mathematical author file or canonical state was changed.
6. On the explicit further assignment, compared submission03_TP_repaired directly against the preserved original, read all changed passages, and copied its statement/proof/binding to `frozen_TP_repaired/`. Wrote TP_REVISED_ADDENDUM.md and rebound the final T/P assessment to its independently recomputed hashes. SC submission02 was not changed.

## Reproducible PDF commands

From the workspace root, using the already installed Poppler executable:

```powershell
pdftoppm -f 11 -l 14 -scale-to 1500 -png 'results/c018_topology/T001/authors/TOPOLOGY/downloads/garofalo_lin_1986.pdf' 'results/c018_topology/T001/reviews/R2/source_renders/GL86'
pdftoppm -f 4 -l 5 -scale-to 1500 -png 'results/c018_topology/T001/authors/SC/downloads/Kirsch_1993.pdf' 'results/c018_topology/T001/reviews/R2/source_renders/Kirsch'
```

GL86 PDF pages 11-14 are printed pp.254-257. Kirsch PDF pages 4-5 are printed pp.83-84. All produced images were viewed. Relevant source equations remained legible.

## Nonmathematical tool issues, preserved

* An initial file inventory tried `results/c018_topology/T001/downloads/lead`; it did not exist. The actual permitted path was `downloads/lead`, which was then used.
* A read-only Python PDF availability probe (`python -c` with an import of fitz) returned exit code 1 without text. No Python environment was installed or repaired. The installed `pdftoppm` command supplied the required renders.
* Poppler emitted `Syntax Error: No display font for 'Symbol'` while rendering. It nevertheless exited zero and generated all six requested PNGs. Visual inspection confirmed the relevant formulas in the images. This warning is not mathematical evidence against a theorem.
* Long text reads could be display-truncated; targeted line reads and primary PDF views supplied the relevant omitted portions. No conclusion relies on an unseen truncation or an author statement that a source was checked.
* An initial console summary used Select-Object on an ordered dictionary and displayed null properties. Reading the saved DELTA_CHECK.json directly confirmed all four actual stored checks were true. CHECK_BINDINGS.ps1 rechecks those booleans from the saved JSON.

There was no proof-verifier call, model spawn, external message, Git/Goal operation, installation, or service modification. No numerical computation was used as a mathematical certificate.
