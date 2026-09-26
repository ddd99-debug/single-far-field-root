# L1 source and attempt log

This is a bounded targeted lookup, not an exhaustive novelty audit. All research files are under tasks/L1. Initial judgment was saved after reading the original input and common packet and before reading the one historical note phase_074/PERMITTED_FAMILY_AND_SCREEN.md. The staged B documents and current author drafts were not read. The local workspace search-math-results skill was read; no global skill file was accessed. Native memory was actually initialized and appended.

## Actual search records

Each arxiv_query_0.json through arxiv_query_4.json and arxiv_query_shell.json stores the exact natural-language query and the actual search_arxiv_theorems output. These cover, respectively: the second-containing-eigenvalue theorem; arbitrary smooth obstacle Hessian; all-order sound-soft shape derivatives; Costabel–Le Louër smooth pulled-back operators; explicit star-shaped CFIE inverse; and the same-origin radial π/k width criterion. The retrievals mostly returned related or irrelevant theorems and were not promoted to applicable statements without primary-text checking.

web_query_1.json through web_query_7.json and web_query_shell.json/web_query_shell2.json/web_query_shell3.json preserve the actual web-tool returned outputs. **Logging limitation:** these files store returned text, not the full original web request objects; exact original web query strings were not all persisted, and no later reconstruction is passed off as the original request. The six native theorem-query strings are preserved exactly. Web work was focused on the named primary sources below and the radial-width antecedent; it did not justify an exhaustive absence assertion.

## Primary reads and fetch status

| Source | Primary location / local stem | Actual scope read and role |
|---|---|---|
| Ikehata, arXiv1912.05139 | https://arxiv.org/pdf/1912.05139 ; Ikehata1912.05139 | Entire7page text, Theorem1.2/Proposition1.1 and proofs, second-eigenvalue discussion. Supports supersolution exclusion; reports but does not substitute for unread Gintides original. |
| Chandler-Wilde–Monk2008, DOI10.1137/060662575 | https://centaur.reading.ac.uk/1386/1/wavenumberexplicit.pdf ; ChandlerMonk2008 | Assumption3, Theorem4.3, Corollary4.4, full Lemma4.5 proof manuscript pp20–25. Actual operator normalization checked. |
| Costabel–Le Louër2012, DOI10.1007/s00020-012-1954-z, arXiv1105.2474 | https://arxiv.org/pdf/1105.2474 ; CostabelLeLouer1105.2474 | Definitions2.1–2.3/3.1–3.4, §4.1, proofs Theorem4.5/Cor4.6/Thm4.8, acoustic Examples4.10–4.11. |
| Potthast1994, DOI10.1088/0266-5611/10/2/016 | https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf ; Potthast1994 | §2, Cor2, Theorem7 and proof. Proof's detailed calculation printed k0, with k≠0 described analogous; disclosed in PROOF. |
| Stefanov–Uhlmann2004, DOI10.1090/S0002-9939-03-07363-5 | https://www.math.purdue.edu/~stefanop/publications/obst.pdf ; StefanovUhlmann2004_alt | Entire3page manuscript, Theorem1/Prop1/Lemma1 and all proofs. Exact radial width criterion not displayed. |
| Bao–Ma–Lai–Li arXiv2501.03719v2 | https://arxiv.org/pdf/2501.03719 ; BaoMaLaiLi2501.03719 | §2 definitions, §3.1 first/second and recurrence proof, §5.1 acoustics, conclusion. Definition2.4/Eq2.9 visually checked in BMLL_page4.png. Countertested; not foundational import. |
| Escapil-Inchauspé–Jerez-Hanckes arXiv2011.10344 | https://arxiv.org/pdf/2011.10344 ; EscapilJerez2011.10344 | Theorems3/4, §6 proof, differentiability scope; first-order regularity did not by itself supply Hessian. |
| Chandler-Wilde–Graham–Langdon–Lindner2009, DOI10.1216/JIE-2009-21-2-229 | https://centaur.reading.ac.uk/1615/1/saveasdialog.pdf ; ChandlerGrahamLangdonLindner2009 | §2 Assumption2.1 and Theorem2.2 statement; then original CW–Monk primary proof obtained. |

All successful PDF files and pdftotext extractions are retained in downloads/. No runtime or package was installed. Existing Poppler was used for text extraction and the one definition screenshot.

Failed attempts preserved or disclosed: Gintides2005.pdf is **CAPTCHA HTML, not a PDF** (14371bytes); publisher DOI10.1088/0266-5611/21/4/001 returned a Radware challenge, and pdftotext failed. Do not cite it as read. Hettlich–Rundell1998 author repository content request returned403 and no proof was obtained. Initial CW–Monk download timed out after196608 of320498bytes; resuming the same URL succeeded. A web-tool fetch of that source was denied (web_source_CWMonk.json); an alternate personal.rdg.ac.uk fetch had an SSL name failure, with no certificate bypass. The Escapil–Jerez PDF yielded an xref250 reconstruction warning but readable text. Initial Purdue /~stefanov/ URL had an SSL handshake failure; the /~stefanop/ author URL succeeded. These failures were not treated as mathematical evidence.

## Exact computation

exact_checks.py uses only Python's standard-library fractions.Fraction. It checks the scalar resolvent-remainder identity, rational bound773/25<31, and two paths through the literal BMLL quotient. It was run with the explicitly permitted installed interpreter and output persisted as exact_checks.json. The physical formulas themselves are derived in PROOF.md. No discretized scattering solve or finite-mode residual was called an exact certificate.

## Rejected implications

Forward CFIE invertibility does not imply a real inverse-shape direction exists. First shape differentiability does not alone justify a Hessian. A radial coefficient chart at a nonspherical wall is not the fixed normal chart at second order. A containing-domain spectral exclusion does not exclude a thin discrepancy domain. A one-sided radial width of zero can correspond to an empty defect and is not itself a contradiction. Failure to locate the exact π/k statement does not establish novelty. No result here settles arbitrary smooth physical obstacles.
