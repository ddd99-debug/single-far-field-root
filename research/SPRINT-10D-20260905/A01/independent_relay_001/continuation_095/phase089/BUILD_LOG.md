# Actual C095 build and display record

Installed tool: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023); version command exited0. Existing executable only, no package installation or configuration change. Machine-specific commands and full stdout/stderr/logs remain in build_records and private tooling records, outside the portable packet.

## 20261001T193754Z

- Pass 1: 2026-10-01T19:37:54.695385+00:00 to 2026-10-01T19:37:56.286773+00:00; exit 0.
- Pass 2: 2026-10-01T19:37:56.287773+00:00 to 2026-10-01T19:37:57.230319+00:00; exit 0.

Actual PDF SHA256: 57d733b23e052f0644f28e69f8bdc66dc758beaf2fcdeaaab4ab6fd7fc0e674c. Successful: true.

Warnings:

- Overfull \hbox (0.11653pt too wide) detected at line 26
- Overfull \hbox (35.53917pt too wide) detected at line 29
- Underfull \hbox (badness 2951) in paragraph at lines 9--10
- Underfull \hbox (badness 1968) in paragraph at lines 10--10
- Underfull \hbox (badness 1565) in paragraph at lines 90--95
- Overfull \hbox (62.34492pt too wide) detected at line 257
- Package amsmath Warning: Foreign command \atopwithdelims;
- Overfull \hbox (22.5234pt too wide) detected at line 28
- Underfull \hbox (badness 2818) in paragraph at lines 310--317
- Underfull \hbox (badness 1253) in paragraph at lines 12--14
- LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.

## 20261001T194356Z

- Pass 1: 2026-10-01T19:43:56.543929+00:00 to 2026-10-01T19:43:57.506297+00:00; exit 0.
- Pass 2: 2026-10-01T19:43:57.517457+00:00 to 2026-10-01T19:43:58.457352+00:00; exit 0.

Actual PDF SHA256: ba7309c63d45cd8e62793fd6927b8401518e0ba02c5e87e367905b731c4ff759. Successful: true.

Warnings:

- Underfull \hbox (badness 2951) in paragraph at lines 9--10
- Underfull \hbox (badness 1968) in paragraph at lines 10--10
- Underfull \hbox (badness 1565) in paragraph at lines 90--95
- Underfull \hbox (badness 2818) in paragraph at lines 312--319
- Underfull \hbox (badness 1253) in paragraph at lines 12--14

## Final compiled v002 source boundary

The second recorded build binds all12 TeX inputs and confirms they were unchanged during its two passes. Actual PDF has47 A4 pages,596105 bytes; all fonts embedded. PDF metadata has no author/contact or machine path; no JavaScript. Extracted text has no double-question-mark unresolved reference. Sampled rendered pages1,10,25,33,43 were visually inspected without observed clipping or formula overflow. This is sampled display QA, not independent proof certification.

Any later writer scope revision requires a new actual build and distinct source/PDF binding; this record does not preapprove changed bytes.

## Final v003 clean build: 20261001T200220Z_clean

The revised source was copied into a clean isolated build directory. Three actual pdflatex passes exited 0; the third stabilized .aux/.toc/.out and cleared the rerun/undefined-reference warning. The twelve TeX inputs were unchanged during the build.

- Pass 1: 2026-10-01T20:02:21.018944+00:00 to 2026-10-01T20:02:22.098525+00:00; exit 0.
- Pass 2: 2026-10-01T20:02:22.099936+00:00 to 2026-10-01T20:02:23.076456+00:00; exit 0.
- Pass 3: 2026-10-01T20:02:23.087947+00:00 to 2026-10-01T20:02:24.087196+00:00; exit 0.

PDF: 47 A4 pages, 596895 bytes; SHA256 6ad27ab3c21e6997ee481a1652713f13498971033ac32e48afd0250bd5536426. The five retained underfull paragraph warnings are cosmetic; no overfull box, undefined reference or rerun warning remains in the final log. Clean reproduction instructions now require rerunning until stable, rather than promising that exactly two passes suffice.

Lead sampled visual QA of v003 pages 4, 25 and 46 found no clipping or formula overflow. This is not an all-page lead visual audit or mathematical verification. Exact build command, version, stdout/stderr and source hashes are retained in build_records/20261001T200220Z_clean_receipt.json and associated logs.

## Independent R2 v002 reproduction

The R2 first report records a separate clean source-only build requiring three passes, all exit0. Its converged extracted text is byte-identical to the supplied v002 PDF (text SHA2567850a2cf3112038781553c05f0edc3ff2fa7c7df55ed87487105989495ae963b); PDF bytes differ and are not claimed identical. R2 inspected all47 pages in contact sheets and reconstructed the full source chain. Detailed actual receipts are preserved in reviews/R2; these checks are independent editorial/reproduction evidence, not service verification.

## Independent R2 v003 reproduction

R2 rebuilt all unchanged v003 sources and compared the complete extracted text byte-for-byte with the supplied PDF (text SHA256ee59e30e74786c756d0ff6ee254f3988904d75d7c4afefa567f5ef2fbf17bd95). Its checker initially misread a package banner as a rerun warning and executed five successful passes; passes3–5 were identical and convergence already occurred at3. This checker issue is preserved, not attributed to the manuscript. R2 re-rendered all47 pages:28 were image-identical to its inspectedv002 pages and all19 changed pages were inspected. Exact scope and actual receipts are in reviews/COMPLETENESS_AND_PACKAGE.md and reviews/R2.
