# Search and reading ledger

Retrieval date: 2026-10-21. All contents are exploratory advice, not accepted project facts. Files live under this helper home; no global store, SURVEY.md or ROUTES.md was edited. No actors or workers were started. No mathematical computation was run. Downloading, text extraction and checksums are document-management operations.

## Supplied context read

The helper home did not contain the supplied sources. The following exact paths were read in the enclosing **same project**, `/home/ddd/src/Pharos/runtime/projects/sff2d-connected/`: `PROBLEM.md`, `OPERATOR.md`, `expert_guidance/GUIDANCE.md`, `materials/launch-20261021/START_HERE.md`, `materials/rethlas-history-20261021/START_HERE.md`, and `REPORT.md`, `RESUME.md`, `PROOF_INVENTORY.md`, `REVIEW_SCOPE.md` under `materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/`. No other project's files were accessed. Main retains responsibility for the deeper history audit.

## Downloaded primary texts

Each listed PDF version was downloaded and extracted once. Same-basename `.txt` files are the `pdftotext -layout` extraction. Exact theorem hypotheses, reading scope, inputs, transfer limits and correction checks are in the linked notes. Files without version suffixes in their local names have the explicit version below.

| Local PDF basename | Version / primary download | Note and decisive read |
|---|---|---|
| `1912.05139v1` | [arXiv v1](https://arxiv.org/pdf/1912.05139v1), 2019-12-11; manuscript final 2012-02-10 | [note](1912.05139.md); entire paper, positive quotient and comparison-domain construction; p.3 visually checked for closure bars |
| `stefanov-uhlmann-2004` | [author manuscript](https://www.math.purdue.edu/~stefanov/publications/obst.pdf), journal 2004; manuscript revision date absent | [note](stefanov-uhlmann-2004.md); entire manuscript, full comparison component and enclosure proof |
| `math-0307004v2` | [arXiv v2](https://arxiv.org/pdf/math/0307004v2), 2006-01-19 | [note](math-0307004.md); complete §§1–3 proof, with next item |
| `math-0601406v1` | [arXiv v1](https://arxiv.org/pdf/math/0601406v1), 2006-01-17 | [note](math-0601406.md); complete corrigendum, exhaustive ordering repair |
| `honda-nakamura-sini-2008` | [RICAM Report 2008-05](https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf) | Initially read extension/nonanalyticity statements; superseded for exact use by journal version below |
| `honda-nakamura-sini-2013` | [journal PDF](https://link.springer.com/content/pdf/10.1007/s00208-012-0786-0.pdf), online 2012-02-04; Math. Ann. 355 (2013), 401–427 | [note](honda-nakamura-sini-2013.md); §§2.1–2.2, Theorem 2.12, Taylor reconstruction interface |
| `1009.1262` | [arXiv v1](https://arxiv.org/pdf/1009.1262v1), 2010-09-07 | [note](1009.1262.md); reflection theorem, characteristic kernels, monodromy and contour reduction, exceptional local reflection |
| `2310.05581` | [arXiv v1](https://arxiv.org/pdf/2310.05581v1), 2023-10-09 | [note](2310.05581.md); A.3, complete Theorem 2.9 proof, Theorem 2.10 statement and acoustic application |
| `1402.2888v2` | [arXiv v2](https://arxiv.org/pdf/1402.2888v2), 2014-04-07 | [note](1402.2888.md); all §2 division/convergence proofs and §4.3 algebraic argument, §4.4 consequence |
| `1506.08041` | [arXiv v3](https://arxiv.org/pdf/1506.08041v3), 2016-04-26 | [note](1506.08041.md); main statements, §2.2 and complete §6.1 quantitative proof |
| `2610.12206` | [arXiv v1](https://arxiv.org/pdf/2610.12206v1), 2026-10-08, preliminary preprint | [note](2610.12206.md); input quantifiers, Proposition 3.5, Lemmas 4.8–4.14, Theorem 4.1 proof; not a full correctness audit |

Latest arXiv versions were checked against their landing-page histories. Exact-title/author/DOI plus correction/erratum searches found the required Alessandrini–Rondi corrigendum. No other separate correction was located in the bounded searches; absence is not certified. The current GUIDANCE do-not-cite check found no named prohibition for the papers used. Earlier sources cited inside these papers were not all recursively read; each note identifies material remaining external inputs.

`gintides-2005-access-response.html` is the IOP access-challenge response, **not** a paper. See the [access-gap note](gintides-2005-access-gap.md). No author contact or access-control bypass was attempted. `1912.05139v1-page3.png` is a page rendering used to distinguish closure bars. `../papers/SHA256SUMS` records the saved PDF checksums.

## Theorem-search queries

Five `search_arxiv_theorems` calls used the following distinct complete-statement probes. The service returned results; weak mathematical matches were not an infrastructure outage.

1. “A bounded sound-soft obstacle in two dimensions is uniquely determined by the far-field pattern for one incident plane wave at one fixed frequency if a positive supersolution of the Helmholtz equation exists in a containing domain.” (8 results)
2. “Let u be a solution of the Helmholtz equation and let v be a positive supersolution. Then div(v squared grad(u divided by v)) and a spectral bound imply uniqueness of an obstacle from one incident wave.” (6 results)
3. “A sound-soft polygonal obstacle is uniquely determined by the far-field pattern for one incident plane wave using reflection of nodal lines.” (6 results)
4. “Let u be a complex solution of the Helmholtz equation in a bounded planar domain with zero Dirichlet data. If the phase has a single-valued real lift, then u is a constant complex multiple of a real eigenfunction.” (5 results; a search target, not a claimed theorem)
5. “The ratio of two real harmonic functions with the same zero set extends to a real analytic function and satisfies a Harnack inequality.” (5 results)

The hits were mostly unrelated or changed the geometry/data. In particular 2403.07340, 1812.09009, 2004.04392 and 2005.04676 were not promoted to relevant bounded smooth sound-soft theorems. Papers not actually useful to a mechanism were not downloaded just to enlarge the bibliography.

## Web-search families and outcomes

- Exact seed titles; positive supersolutions + Helmholtz + obstacle uniqueness; Ikehata + corrections; Faber–Krahn + Gintides + single wave; fixed angle + local uniqueness. These supplied Ikehata, the Stefanov author PDF and the Gintides access gap.
- Single plane wave + sound-soft + polygonal/polyhedral; Alessandrini–Rondi + corrigendum; nodal lines + Cheng/Yamamoto; Rondi + unique determination + current arXiv. These supplied both AR files and the 2023 reflection abstraction. Cheng–Yamamoto's correction and Liu–Nachman's old preprint are leads, not read premises.
- Smooth/nonanalytic/analytic boundary + single measurement + inverse obstacle; analytic extension + Honda/Nakamura/Sini; exact DOI and institutional PDF. These supplied the early report and then the final journal paper. The final journal was used for hypotheses and numbering.
- Helmholtz + analytic curve + reflection; non-local reflection + Savina; title + corrigendum. These supplied the exact remainder formula; earlier 1993/1999 reflection papers were not used as read premises.
- Harmonic ratios + same zero set; real analytic division + nodal singularities; Helmholtz + nodal Harnack; complex eigenfunction + phase lift. These supplied both Logunov–Malinnikova papers, including the earlier division proof after the later paper exposed that dependency.
- `"Helmholtz" "probability current" "nodal" uniqueness`, `"sound-soft" "phase current"`, `"inverse obstacle" "phase" "nodal domains"`: mostly wave-statistics/vortex or flat-node results, no located theorem supplying the original-source phase-period bridge. No physical counterexample was pursued.
- Current 2025/2026 + smooth planar + Schiffer/single measurement searches supplied 2610.12206. Reading Theorem 1.2, Remark 1.4 and the weighted-bound proof exposed the pair-dependent chosen-input quantifier. Its title is not evidence for fixed-plane-wave uniqueness.

The result is a focused mechanism survey, not an exhaustive proof of literature absence. No whole-goal impossibility search was performed. The final digest separately grades source clarification, untested structural probes and actual progress on the central matching difficulty.
