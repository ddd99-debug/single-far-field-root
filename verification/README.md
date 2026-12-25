# What has actually been checked

The [proof map](../docs/construction.md) identifies the exact passages. All work in the first two columns below concerns the October versions. The last column identifies the new offline checks.

| Claim | Mathematical text and historical review | Current check and its limit |
| --- | --- | --- |
| Shell and infinite inverse | Appendix A, E.1. The matrix reader built a separate implementation after seeing part of the author's code. | Recomputed seed and radial intervals. [Lean](../formal/README.md) checks numerical consequences. The tail inequalities, space change and summability remain analytic. |
| Local analytic selection | §2 and Appendix B. The section reader and terminal synthesis identified the scope of the differentiated estimate. | [Corrected product rule](../paper/erratum.md) and v003 version binding. No kernel proof of the iteration. |
| Physical torus response | §3.1 and Appendix C. The torus report concerns the frozen proof. | Source comparison and [estimate locators](../docs/construction.md). No numerical solve of the final geometry. |
| Joint zero | §3 and Appendix D. The degree reader examined the boundary homotopy and compact limit. | The manuscript records the orientation and uniform tail. No computer proof of the degree calculation. |
| Return to one plane wave | (3.9)–(3.11), Propositions 3.5–3.6. The terminal report checks the interfaces. | The reader edition retains the exact argument. External specialist assessment remains outstanding. |
| Version control | Two complete readings and one fresh C093 service response. C094 had five roles. C095 had two editorial readers in addition to its editors. | [Ten records](../examples/c093.json) checked for subject and order. These counts are not independent votes on the theorem. |

The two complete C093 readings had prior context. The C094 matrix reader saw embedded operator code before assembling a separate check. Neither stage warrants a claim of blind testing. The C095 readers checked equivalence and completeness. A verdict on one statement never migrates to a new text.

## Recompute the interval data

Use `python -B verification/check.py` with CPython 3.12.14 from the root. The [runner](check.py) checks the portable sources, stages both in a temporary directory, starts isolated interpreters with assertions enabled and compares every output field. It rejects any serialization difference except line endings. The original radial program uses the platform's text newline.

| Program | Reference and SHA-256 on the tested Windows build |
| --- | --- |
| [Seed](programs/seed_interval.py) | [CERT.json](expected/CERT.json) · `0dbadaf54a48a6a4a174cf1b17858734b97ad4ef00f11a09c8b02b6c4db5393d` |
| [Radial](programs/radial_replay.py) | [radial_replay.json](expected/radial_replay.json) · `a54dfa7d97715c4a62e2e0e62ecb190178b20873d8f828cb039dbdfa7d2799c5` |

The expected signs in increasing parameter order are $+,+,-$ at $0,0.08,0.09$. The five radial signs are $+,+,-,-,-$ at degrees $1,2,4,5,6$. The Windows replay matched both reference files byte for byte.

### Arithmetic audit

* The interval class uses 100-digit decimal floor and ceiling operations. Square roots take neighbouring decimal values around the rounded roots. Rational endpoints for a Machin identity use alternating arctangent sums with an even 200 terms.
* The trigonometric series use an explicit $8^{402}/402!$ remainder on the stated radial range. The regular spherical series bounds its omitted part by a geometric majorant from the next ratio. The irregular values use a three-term recurrence.
* A midpoint inverse proposes a preconditioner. Directed products then bound the actual residual on the entire parameter cell, including coupling to tail columns. The midpoint calculation alone carries no certification.
* Inspect [Appendix A](../paper/appendices/infinite_inverse.tex) before using a calculated row bound beyond the computed indices. The code evaluates constants in analytic inequalities. It does not prove the inequalities or infer a nonlinear endpoint from floating-point diagnostics.

### Version boundary

The literal seed fence had 9,249 bytes. The historical export omitted one final LF and had 9,248. The portable C095 seed adds an operating-system guard to the output path. The radial program is unchanged. [Appendix E](../paper/appendices/certificate.tex) records all three input hashes. This edition supplies the portable copies and a new runner. Run the runner only. Direct execution of the old programs writes beside the scripts.

[Back to the case](../README.md)
