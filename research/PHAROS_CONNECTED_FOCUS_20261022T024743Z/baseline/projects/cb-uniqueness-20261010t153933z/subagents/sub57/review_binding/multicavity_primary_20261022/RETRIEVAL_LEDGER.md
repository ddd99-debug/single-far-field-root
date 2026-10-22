# C3 bounded source retrieval, 2026-10-22 UTC

Advice-only records. Public mathematical queries only. No message to authors,
authentication change, computation, or proof submission.

- Existing exact files reused, without re-download or re-extraction:
  `literature/papers/1302.2865.pdf/.txt` (arXiv v1, 2013-02-12);
  `literature/papers/1504.05425v1.pdf/.txt` (v1, 2015-04-21).
  arXiv abstract/history pages checked for both; each listed v1 only.
- Native theorem search: the query on equal Dirichlet cavities with
  exponentially small splitting returned four Neumann/collapsing-domain
  mismatches. None imported. Two targeted gm_search calls returned
  `Error executing tool gm_search`; this was not recorded as no matching work.
- BHM1994 metadata obtained from Crossref and saved as
  `BHM1994_crossref.json`. Exact DOI is
  `10.1215/S0012-7094-94-07306-7`, Duke Math. J. 73(1), 163–176.
  OpenAlex exposed the legacy Euclid identifier `1077288611`; neither
  OpenAlex nor Semantic Scholar supplied an open full-text URL.
- Publisher full URL:
  https://projecteuclid.org/journals/duke-mathematical-journal/volume-73/issue-1/Lower-bounds-on-the-interaction-between-cavities-connected-by-a/10.1215/S0012-7094-94-07306-7.full
  Web returned an Incapsula incident rather than paper text.
- Publisher Download URL:
  https://projecteuclid.org/journalArticle/Download?urlid=10.1215/S0012-7094-94-07306-7
  Shell returned HTML with a .pdf output name. `file` identified it as HTML;
  it was moved out of literature to `BHM1994_euclid_download_failed.html`.
- The direct `.pdf` URL and the following official legacy URLs also returned
  HTML, saved as `BHM1994_direct_response`, `BHM1994_legacy_response`,
  `BHM1994_legacy_page.html`, and `BHM1994_dpubs_response`:
  https://projecteuclid.org/download/pdf_1/euclid.dmj/1077288611
  https://projecteuclid.org/euclid.dmj/1077288611
  https://projecteuclid.org/DPubS/Repository/1.0/Disseminate?view=body&id=pdf_1&handle=euclid.dmj/1077288611
  These are failed retrieval records, not PDFs or theorem evidence.
- Public Brown/Hislop/Martinez publication pages were checked for this
  exact paper. No usable full-text link was recovered in this bounded pass.
  No claim is made that no such copy exists.
- A targeted version/corrigendum search exposed the Bologna repository item
  https://cris.unibo.it/handle/11585/592078
  and its supposedly accepted-manuscript attachment
  https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf
  Shell download returned 403 and created no local PDF. Web exposed a
  nine-page PDF; lines 0–184 were read. Wrapper names Duyckaerts, Grigis,
  Martinez and the 2016 publication; body names only Duyckaerts and Martinez,
  states Theorem 2.1, and imposes analyticity near the exterior mouth.
  The body therefore was not silently identified with the local arXiv v1
  or asserted identical to the final published text. No extra primary paper
  was added to this task.

Exact read ranges and mathematical applicability are in the delivered
`control/launch-20261021/C_MULTICAVITY_EXPONENTIAL_COUPLING_SOURCE_MAP.md`.
No new primary PDF was successfully downloaded; the two existing files
remained unchanged. BHM1994 remains NOT_READ, not nonexistent.
