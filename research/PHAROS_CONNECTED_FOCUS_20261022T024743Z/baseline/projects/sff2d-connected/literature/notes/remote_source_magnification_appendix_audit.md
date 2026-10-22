# Remote-source magnification: bounded Appendix A.2 retrieval audit

**Sub3 · 2026-10-21, 13:45 UTC · advisory literature record, not a verified fact.**

**Outcome:** Appendix A.2 was **not obtained**. Distinct author, institutional-repository and public-preprint routes were checked below. The only readable part of the exact article recovered was the publisher-supplied first-page preview, printed p.536. This bounded retrieval is finished; the requested mathematical reading of A.2 is **not** finished. No quantitative primary interface for refining ZF's normalized error was recovered.

In particular, this record does **not** conclude that A.2 lacks such an estimate. Its contents remain unknown. It would be equally unjustified to call its argument merely formal, to call it a uniform error theorem, or to assert that it covers only a three-dimensional source-distance factor.

## 1. Exact source and reading scope

V. M. Babich, D. B. Dement'ev, B. A. Samokish and V. P. Smyshlyaev, *On Evaluation of the Diffraction Coefficients for Arbitrary “Nonsingular” Directions of a Smooth Convex Cone*, SIAM J. Appl. Math. **60**(2), 536–573, DOI [10.1137/S003613999833366X](https://doi.org/10.1137/S003613999833366X).

The printed first page identifies the four authors, the volume/pages, receipt on 2 February 1998, acceptance of the revised version on 10 November 1998, and electronic publication on 11 January 2000. The “July 2006” date on ResearchGate's enclosing record is not a date of a separately inspected article version. The first page describes the cone problem with Dirichlet or Neumann boundary conditions; it does not expose A.2's assumptions or conclusions.

Readable primary material retained:

- [Publisher first-page preview, p.536](../papers/bdss2000-publisher-preview-p536.txt): a provenance-labelled web-tool text extraction of the public publisher preview on [ResearchGate](https://www.researchgate.net/publication/238831890_On_Evaluation_of_the_Diffraction_Coefficients_for_Arbitrary_Nonsingular_Directions_of_a_Smooth_Convex_Cone). This is **one page, not the article PDF**; typography may be lossy.
- [DGS07, existing full PDF](../papers/dominguez-graham-smyshlyaev-2007.pdf), used only for the already identified citation and its immediate context; [rendered printed p.497](../papers/dgs2007-p497-source-limit-citation.png) visually checked in this continuation.

**Precisely missing:** the entire §A.2 cited by DGS, including the source placement and magnification formula, definitions of its Green function and normalized solution, all assumptions and estimates in that subsection, and whatever preceding setup/lemmas its argument requires. Without the body, its exact page range, equation numbers, topology of convergence and dependence of constants cannot honestly be supplied. No complete setup for interpreting A.2 has been read.

### DGS citation locator correction

In the locally saved published DGS07 version, Corollary 5.3 starts on **p.496**, but the parenthetical pointing to [6, Sect. A.2] is on **p.497**, after (5.14), in the illuminated-zone part of its proof. DGS describes taking increasingly distant, magnified point sources to handle plane-wave incidence. This corrects the shorthand “p.496” in the previous sub3 report and task locator; it changes no mathematical conclusion. The page image above makes the location directly checkable.

That parenthetical supplies no source-distance-scaled error formula of its own. The existing DGS exponential plane-wave **upper** statement remains at its accepted scope. This retrieval failure is not a reason to withdraw it or enlarge it.

## 2. Normalization and limit-order ledger

The known normalization below is carried forward from [the completed constants audit, §6, (D1)](creeping_constants_normalization_audit.md), **not attributed to A.2**. With the previously audited two-dimensional convention,

\[
g_-(x,y)=\frac{i}{4}H_0^{(1)}(K|x-y|),\qquad y_R=-Rd,
\]
\[
b_R(K)=\frac{e^{iKR+i\pi/4}}{\sqrt{8\pi KR}},\qquad
a_R(K)=b_R(K)^{-1}
       =\sqrt{8\pi KR}\,e^{-iKR-i\pi/4}.
\]

The free incident field has the fixed-frequency leading normalization \(g_-(x,y_R)\sim b_R(K)e^{iKd\cdot x}\) on bounded observation sets. For the opposite Green sign \(g_+=-g_-\), the corresponding magnification is \(-a_R\). No scattering-error or joint-limit theorem is asserted by this bookkeeping.

| Object or limit | Precisely available baseline | What A.2 would have to settle; actual reading status |
|---|---|---|
| Free 2D source; fixed \(K>0\), \(R\to\infty\), bounded \(x\) | The factors \(b_R,a_R\) above, from the earlier audit | A.2's own source normalization is unread; it must not be identified with these factors by name alone. |
| Exact scattered/total field at fixed \(K\) | The relevant normalized comparison would use \(a_R U_R\), with \(U_R\) consistently defined as the total field for incident \(g_-(\cdot,y_R)\) | Whether A.2 proves convergence, in which spaces/regions, and at what rate: unknown. This note does not prove that transfer. |
| Actual boundary current | If \(q_R=\partial_\nu U_R\) is defined using the audited outward normal, the corresponding quantity to compare is \(a_Rq_R\) | No A.2 trace/derivative estimate has been read. This notation does not obtain a current error by differentiating a field error. |
| Source-dependent approximation error \(E_R\) | The normalized error is \(a_RE_R\). The earlier report identifies the missing \(R^{-1/2}\) decay and associated frequency normalization | No primary estimate for this quantity was recovered. An unscaled error bound uniform in \(R\) is not the distance-scaled estimate being sought. |
| First \(R\to\infty\) at fixed \(K\), then \(K\to\infty\) | A distinct two-stage question; the free-source normalization alone pays neither scattering step | A.2's order of limits and the \(K\)-dependence of its constants: unread. |
| Joint \(K,R\to\infty\), or a prescribed \(R=R(K)\) | No joint regime or uniform normalized complex error is supplied by this audit | Any allowed relation between \(K\) and \(R\), uniformity range and remainder rate in A.2: unread. No interchange of limits is justified here. |
| 2D \(R^{-1/2}\) versus 3D \(R^{-1}\) | The planar requirement comes from the already fixed 2D normalization | The paper's cone subject does not determine the generality of its appendix. Neither a 2D remainder factor nor a claim that A.2 has **only** the 3D analogue can be made without reading it. |
| A parametrix usable for DGS's planar problem | DGS points to A.2 as an example of the source-limit procedure | Whether A.2 gives an abstract dimension-independent argument, a cone-specific proof, or a formal prescription: unknown. |
| Frequency and shape parameters | Previous report's unverified interfaces remain open | No shape-family uniformity, explicit frequency prefactor, or uniform constants have been recovered. Sub2's separate source audit is unaffected. |

This table records the questions left open by an **access failure**, rather than negative mathematical findings about the appendix.

## 3. Consequence for max's interface

There is no new A.2 estimate to hand to max. The outstanding source-level item remains a quantitative estimate for the **actual error in the required field/current norm**, with the incident amplitude retained before magnification. Schematically, a useful error statement would control

\[
\|E_R(K)\|_X\le |b_R(K)|\,\varepsilon(K)
\]

on explicitly stated source-distance and frequency ranges. This is a **description of the missing interface, not a quotation or a proposed proved theorem**: \(X\), the creeping weights, \(\varepsilon(K)\), the complete leading field, and all constants still have to be taken from a justified statement. For a current application the error must itself be a current error or be accompanied by sufficient trace regularity; the displayed schematic cannot authorize differentiation. Any actual finite-source geometric dependence of the weights/leading terms must also be retained during the limiting argument.

The necessary information would include the Green/normal conventions, precise magnification, fixed-frequency or joint quantifiers, regions/norms, source-distance factors in remainders, and explicit frequency dependence of constants. An accessible A.2 might settle some of these, but this audit cannot say which.

The previous positive Airy branch/action and formal excitation formulas (A1–A5, C1–C4) remain intact. The proof-based evidence concerning ZF's printed \(c^{-2/3}\) remains evidence of a typo, without an official correction. The printed \(K^{1/2}\) versus formal \(K^{1/6}\) discrepancy is **unchanged**. No two-phase Gram lower bound, physical transfer, pressure estimate, original physical counterexample or new proof submission is supplied. Max's W9 sequence and all sibling tasks remain untouched.

## 4. Retrieval ledger

Access date: **21 October 2026 UTC**. Searches used this exact source's title/DOI, the four authors and their institutions, plus “preprint” and PDF/PostScript variants. No blocked SIAM article/PDF endpoint was retried. Technical failures below are not evidence that a repository has no copy.

| Distinct route | Concrete access and outcome |
|---|---|
| Existing project context | Read fixed `PROBLEM.md`, current `expert_guidance/GUIDANCE.md`, relevant operator preference; searched pinned global memory for the exact source. Reused main's recorded completion of the earlier constants audit. Read only its relevant concluding source-distance/access sections, not the books or whole ZF papers again. |
| DOI-to-repository discovery | [OpenAlex exact DOI record](https://api.openalex.org/works/https://doi.org/10.1137/S003613999833366X) identifies work W2079677691 and the exact UCL record. At retrieval, both listed locations had `pdf_url: null`, `best_oa_location` was null, and `any_repository_has_fulltext` was false. These are index metadata, not proof of worldwide unavailability. The selected record is saved. |
| UCL institutional repository | Exact record [1323584](https://discovery.ucl.ac.uk/1323584/) and its `/id/eprint/1323584/` form were not readable through the web tool; direct ordinary download of the record returned HTTP 403. No attachment was obtained. [Author browse page](https://discovery.ucl.ac.uk/view/people/VPSMY51.date.html) was readable but listed only six recent works, not the target. |
| UCL author pages | [Current institutional profile](https://profiles.ucl.ac.uk/29293-valery-smyshlyaev/publications) exposed no readable publication text to the web tool. The guessed legacy `https://www.ucl.ac.uk/~ucahvps/` path returned 403; it was not verified as a functioning author page. |
| Bath author homepage | [MathNet's author page](https://www.mathnet.ru/eng/person37285) explicitly links `http://people.bath.ac.uk/masvps/`. The HTTPS form redirected to the generic Bath university homepage, not a publication list. A bounded public Wayback CDX query for that author directory failed at the network/TLS connection; no archive contents were inspected. |
| Bath public preprint collection | [Departmental preprint index](https://www.maths.bath.ac.uk/preprints/) fetched successfully (HTTP 200), although the web tool had failed. Its displayed collection runs from 2006 back to 1993 and links gzipped PostScript files. Search of the saved index for the title and author variants found no target entry. The cone match was a different paper, not downloaded or used as a substitute. |
| Bath modern portal | Targeted institution/title queries supplied no matching full-text route. The ordinary portal search URL returned 403. This branch is an access/search limit, not a catalogue-wide absence claim. |
| Babich institutional bibliography | [Ioffe-hosted biography/bibliography](https://www.ioffe.ru/trade_union/Photos/physfac67/professors/babich.html) was downloaded and its relevant passage decoded as KOI8-R. It lists the exact SIAM citation (twice), without a linked paper. One duplicate includes “P. 1-51”; no preprint identifier or file is attached, so this is not treated as an obtained 51-page version. The guessed POMI `~babich/` homepage returned 404. |
| POMI public preprint archive | [Preprint index](https://www.pdmi.ras.ru/preprint/) and [1996–2007 archive index](https://www.pdmi.ras.ru/preprint/arxiv.html) fetched successfully. Followed the actual links to the [1997](https://www.pdmi.ras.ru/preprint/1997/index.html), [1998](https://www.pdmi.ras.ru/preprint/1998/index.html), [1999](https://www.pdmi.ras.ru/preprint/1999/index.html), and [2000](https://www.pdmi.ras.ru/preprint/2000/index.html) catalogues, all HTTP 200. Title/author-fragment searches found no matching entry. These are the explicit years checked, not a claim to have searched every historical catalogue. |
| POMI publication record | A targeted search found the exact citation in the institution's [2000 publications list](https://www.pdmi.ras.ru/pdmi/publications/2000). It supplied bibliographic identification, not A.2. The fresh page opening failed; the indexed excerpt was not promoted to a full-text source. |
| Public author-sharing platform | The exact [ResearchGate record](https://www.researchgate.net/publication/238831890_On_Evaluation_of_the_Diffraction_Coefficients_for_Arbitrary_Nonsingular_Directions_of_a_Smooth_Convex_Cone) explicitly offers a request for the full text and exposes a publisher preview ending at printed p.536. Only that preview was read and saved. Its preview-link opening produced a malformed duplicate path/cache failure; a direct record download returned 403. No request was sent to any author. |
| Other public full-text discovery labels | [SciSpace's exact record](https://scispace.com/papers/on-evaluation-of-the-diffraction-coefficients-for-arbitrary-2oe0onlsjs) carries an “Open Access” label but its readable page supplied no actionable PDF link for this article; ordinary download returned 405. The MaRDI exact-title record points back to the DOI. Neither label is evidence of an inspected article. |
| Public preprint search | Exact-title/DOI and author/PostScript searches, including an arXiv-restricted exact-title query, yielded no usable preprint for this article. References in other papers were not treated as copies. A Cambridge PDF hit containing the DOI was opened only to identify it as a different 2021 article, then excluded without a theory detour. |
| Boundary respected | No paywall circumvention, credentials, contact with authors, new actor, computation, fact submission, physical construction or outward publication. Public document download, text decoding/search and rendering the existing DGS page were the only local processing. |

The small HTML/JSON retrieval artifacts, including failed HTTP response bodies, are separated from papers in [remote-source-retrieval-20261021/](remote-source-retrieval-20261021/). They document access, **not mathematical content**. No file is represented as the complete BDSS article or its appendix.

**Stop condition reached:** these distinct public routes supplied no A.2 body. The exact unread passage is identified above; the bounded retrieval ends here rather than replacing it with an unrelated theory search.
