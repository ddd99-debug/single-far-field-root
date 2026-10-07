# Verification result

Run: `20260908T190409Z_869843d98142`

Terminal verdict: `PROVED`, confined to the supplied eight-point auxiliary theorem.
Native JSON verdict: `correct`.

RH_MODE: `AUDIT_RH`. The mathematical roles used `gpt-6-astra / ultra`. Allowed history was the current supplied packet, required verification skills, and freshly retrieved primary sources. No prior verifier verdict was read or used as a mathematical premise.

Independent verification of the complete eight-point auxiliary statement and all supplied proofs found no critical errors or gaps. Fresh 768-bit Arb and exact rational angular reruns passed. The finite-to-infinite inverse, full phase kernel, central outgoing range with smooth pole division, current and growth identities, invariance, artificial nonrange example, auxiliary Herglotz family, actual Y asymptotics, C/J/G reduction, and supplemented all-index carrier asymptotics are justified within their stated scopes. No actual second-order obstruction, nonlinear equality, plane-endpoint continuation, or original inverse-uniqueness conclusion is established.

## Statement and hypotheses

The exact statement is retained in `prompt.md` and the run memory metadata. Its packet SHA-256 is `d0e96d09b7762d26064f088d80ac7e12ce4f135c842b67cb742c738118278721`.

The radii are the first consecutive positive simple zeros of spherical j1 in the specified rational brackets. The outgoing convention is h=j+i y. Exterior fields are smooth through the inner sphere. Real displacements and the stated differentiability topology are required for the Taylor equation. The central sufficiency theorem requires the stated smooth divisible axisymmetric class. The asymptotics fix each radius and its positive carrier constants. None of these assumptions was dropped.

## Coverage and dependency reconstruction

| Statement point | Evidence independently checked | Scope |
| --- | --- | --- |
| 1 | Main §§2–3; two companion transfer-sign arguments; DLMF normalization | Exactly the specified two roots; all angular degrees |
| 2 | Full m=0/2 infinite injectivity; paired azimuthal projections; transfer-sign quadratic form | All smooth real-phase outgoing additions |
| 3 | Taylor coefficients; complete shell kernel; real moment map; conserved annular current | Bounded-annulus Fredholm solvability |
| 4 | Exact two-boundary coefficient equations; rapid-decay characterization; smooth division at both poles | Necessary for the full problem; sufficient for the isolated central block |
| 5 | Actual quadratic product; weighted current identity; entire coefficient decay; factorial growth upper bound; full-kernel invariance | Necessary growth test, without an actual lower bound |
| 6 | Entire artificial forcing and factorial lower bound for its forced coefficients | Exact nonrange example, distinct from actual forcing |
| 7 | Exact trigonometric identity and real implicit function theorem at the two simple roots | Auxiliary fixed-Herglotz family |
| 8 | Actual H-row tail asymptotics; Wronskian residual; C/J/G algebra; corrected all-index summation supplement | Two individual forward carriers only |

The main proof was checked in its written order. The accompanying first-order proof and higher-order note were also checked sequentially; a separate mathematical audit reconstructed both kernel arguments and the product/summation proof. The root inspected their detailed deductions and source-bound computation, and integrated their dependencies. Acceptance rests on those deductions and validated computation, not agreement among reviewers.

Detailed records are in `main_statement_checks.json`, `subaudit_first_order/AUDIT.md`, `subaudit_first_order/audit.json`, `subaudit_product/RESULT.md`, and `subaudit_product/statement_checks.json`. The shared run memory contains 47 statement-check records and 4 grouped reference checks.

The finite Arb computation encloses two 64 by 64 inverse blocks at 768-bit precision. The analytic tail estimate controls the complete operator difference, including the two omitted finite-to-tail entries, by less than 10^-200. Its product with the inverse bound is less than 10^-197; the Neumann argument therefore establishes the infinite inverse. The decay argument restores every original parity residual, including rows zero and one. The Cartesian trace identity proves the polar boundary conditions without division by Psi.

The submitted uniform summation supplement is included in the proof being accepted. The highest-term comparison with the full Legendre derivative includes E_(l-2)^0/E_l^2. The supplement controls polynomial and coefficient errors, lower-j terms, and both infinite summation tails using positive absolute majorants. The frozen abbreviated source does not remain an unsupported premise.

## Fresh computation and source bindings

| Check | Result | Retained evidence |
| --- | --- | --- |
| Arb certificate | Exit 0, 768 bits, both parity blocks and all 128 inverse row sums checked | `subaudit_first_order/fresh_complex_dipole_certificate.json`, complete stdout/stderr, replay metadata and source binding |
| Exact angular checks | Exit 0; exact JSON structural agreement with supplied output | `replay_angular/exact_angular_checks.json`, complete stdout/stderr and source binding |
| Kirsch primary PDF | Fresh download, 596291 bytes; pp.82–88 read and pp.83,86,87 visually inspected | `primary_sources/KIR93.pdf`, extraction, rendered pages, access/Poppler logs |

The certificate source was copied byte-exactly from its named Python fence, SHA-256 `12286057a442f0949742e4a825e3527f61bdc5c8ff7cb7485e34a9bae41fc99a`. Its fresh JSON SHA-256 is `ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`. The angular source binding records its named fence, line interval and SHA-256.

The finite angular calculation is a transcription check. The analytic all-degree proof is checked separately. No finite coefficient-growth or complex-ray probe was used to establish an infinite conclusion.

## External references

Each reference group was first queried through `search_arxiv_theorems`. Related but nonmatching results were rejected as substitutes. Built-in web search and direct primary-source inspection then established the relevant matches. Full lookup results and contextual comparisons are retained in `reference_lookup_raw.json` and `reference_checks.json`.

[Kirsch, Theorem 2.1 and its proof](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf) provide the real C2 sound-soft domain derivative. The packet explicitly extends the linear variational right side to the Herglotz base and linear incident perturbation; its fixed-sphere argument supplies each C^m far-field estimate.

The exact formulas agree with [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49#iv), [the spherical Wronskian](https://dlmf.nist.gov/10.50.E1), [the spherical recurrences](https://dlmf.nist.gov/10.51), and [the Ferrers/Condon–Shortley definition](https://dlmf.nist.gov/14.7.E8). The squared-modulus specialization is used only at positive real radii. Entire conjugation of K is kept distinct from complex associated-function branch conventions.

The authorized interpreter lacked Python PDF readers. The first source-inspection script successfully retrieved the PDF but exited 1 on that missing reader. Existing Poppler completed extraction and rendering without any installation, package change or interpreter replacement. Direct web TeX endpoint errors were likewise followed by successful inspection of the primary HTML equations. These access issues left no mathematical reference unresolved.

## Errors, gaps, and remaining boundary

Critical errors: none.
Mathematical gaps: none.
First unsupported or false implication inside the submitted theorem: none found.
Repair hints: empty.

This result is not a formal Lean proof, and no axiom-check claim is made. The certificate is directed-ball arithmetic joined to a written infinite-tail proof.

The actual transfer defect has not been proved to violate rapid decay or the order-one-half upper bound. No lower bound for its reflected-factor bracket or two-radius combination is obtained. The coupled noncentral outgoing range is not certified by central sufficiency. No full nonlinear family, pure-plane endpoint or original uniqueness conclusion is asserted. Original Goal remains UNRESOLVED.

For the research beyond this completed auxiliary theorem, the first open arrow is: the exact actual nonresonant central forcing must be shown to produce a nonrapid outgoing coefficient sequence (or an equivalent incompatible lower growth bound for N). This is outside the accepted statement.

## Reproduction

Use only the already installed interpreter:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`

Run the retained `subaudit_first_order/certify_complex_dipole.py` with `--output` pointing to a new filename. Run `replay_angular.py` to extract the supplied angular source and reproduce its exact JSON. The replay helpers and metadata retain exact commands and complete subprocess logs. No network or new dependency is needed for either calculation.

`CHECKSUMS.sha256` binds the static input/evidence/report files. The live harness `log.md` and the checksum manifest itself are excluded because the harness can append the live log after finalization. No canonical control files, original source files, other workspaces, Git branches, Device B, publication state, or Goal status were changed.
