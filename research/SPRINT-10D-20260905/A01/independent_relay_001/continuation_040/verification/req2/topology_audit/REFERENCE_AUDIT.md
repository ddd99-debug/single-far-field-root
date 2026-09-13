# Topology/reference audit notes

Run: `20260913T082015Z_dd7c0b9a9a90`

RH_MODE: `AUDIT_RH`. Visibility: submitted statement/proof and local verification instructions only. This child does not write the final verification JSON or modify canonical project state.

The sequential A1/G audit detected no independent local errors or gaps, conditional on the carrying C/F analytic and computational results being independently verified. In particular, the common spare width permits construction above one fixed retained width and uniqueness comparisons at that retained width; the finite-cover cutoffs do not assert a weak-open geometry certificate; and the finite-dimensional transversality proof does not apply unequal-dimensional C1 Sard. Full checks are persisted in the run's `statement_checks` memory.

The three assigned historical references were queried first through `search_arxiv_theorems` with their full described statements. None of those searches matched the requested original source. Native web fallback identified the primary texts. Raw queries, raw web results, expanded hypotheses, comparison and dependency boundaries are persisted in `reference_checks`.

- **Berti, ICTP 2006**: Theorem 1.2.1, H1/H2, the complete iteration proof and Remark 1.2.2 agree with the submitted description. The full [primary ICTP PDF](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf), PDF pp. 4–9, was readable through the web tool. A direct HTTP download timed out. The source is architectural background; physical applicability is proved internally in the submission.
- **Mawhin, 1997**: Theorems 1/2 agree with the submitted description, including the bounded initial set, complete continuity, initial degree and proper-functional conditions. The [publisher page](https://apcz.umk.pl/TMNA/article/view/TMNA.1997.008) and publisher-indexed text from pp. 181 and 183 of the primary PDF supply the statements and Theorem 2 proof; a reprint-indexed p. 182 confirmed H1''. Repeated full-PDF opens/downloads failed by timeout or SSL. This is a full-download limitation, not a false reference or a missing imported proof: the supplied finite polyhedral continuum argument is independent.
- **Benevieri–Furi**: The named construction was identified as *A degree theory for locally compact perturbations of Fredholm maps in Banach spaces*, Abstract and Applied Analysis 2006, Article ID 64764. The [primary author PDF](https://www.ime.usp.br/~pluigi/paper-befu4.pdf), Lemma 3.10 and §5, contains the claimed triangular-block and common-transverse-space comparisons. The full relevant proof was inspected. The submitted citation could be made bibliographically precise, but its incompleteness is not a logical gap because the external Banach Fredholm theorem is explicitly not imported.

Assigned reference findings: **zero critical errors; zero gaps**. This is a scoped child audit, not an original-goal verdict. All original full-class and endpoint limitations remain unchanged.

Reproduction: inspect the exact primary locators and the persisted `reference_checks` records. `fetch_primary.py` and `fetch_primary_log.json` preserve the attempted primary download/extraction process; `benevieri_furi.pdf` and `.txt` are its successful source artifacts. No runtime or package was installed.
