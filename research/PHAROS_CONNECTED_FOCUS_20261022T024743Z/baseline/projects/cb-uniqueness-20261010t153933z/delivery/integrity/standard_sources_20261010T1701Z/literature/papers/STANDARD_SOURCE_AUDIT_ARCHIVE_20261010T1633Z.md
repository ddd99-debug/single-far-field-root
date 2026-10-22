# Source archive record for bounded helper audit, 2026-10-10

Owner: PHAROS helper sub4. Related outputs:

- results/main/b94bf5a4f5a56f58_EXTERNAL_SOURCE_AUDIT.md
- results/main/STANDARD_SOURCE_AUDIT_REVIEW.md

This is an access and provenance note, not a mathematical verdict. PDF page numbers below are 1-based. No existing source PDF was replaced.

## Full PDFs already archived and inspected

| Local file in literature/papers | Original source | Inspected locations | PDF SHA-256 |
|---|---|---|---|
| ChandlerWilde_Graham_Langdon_Spence_2012.pdf | [Bath peer-reviewed version](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), DOI 10.1017/S0962492912000037 | Printed pp. 104–106, 108–111, 113, 115–117; kernel p. 92; domain convention pp. 273–274 | bacd7d051e87345c6a5f84da0956976417b857fbe82fa388f0bc2766a56e3d32 |
| Etingof_etal_0901.0827.pdf | [arXiv:0901.0827v5](https://arxiv.org/pdf/0901.0827v5) | Printed/PDF pp. 8–9, 33; title/version identifiers | 30325e113dcd5d9d6153cb257e1dfca8f44df19ce8d0c3019df63563ac1e0a3c |
| Kaltenbaeck_Skrepek_2020.pdf | [Publisher PDF](https://link.springer.com/content/pdf/10.1007/s00020-020-02588-3.pdf), DOI 10.1007/s00020-020-02588-3 | PDF/article pp. 4–5, Theorem 2.2, Remark 2.3, Theorem 2.4 | 894f0b579aeee2828c523683bf4737dd989caee245a180a6c2656ae4eb64d9fa |
| 1109.5215.pdf | [arXiv:1109.5215v2](https://arxiv.org/pdf/1109.5215v2) | Printed/PDF p. 37, Theorem A.1; first-page version stamp | ddd8f3a7b1648f4a82805b3b6f23ca344b40237002c9a96d7abe69e3103210e5 |

These full PDFs pre-existed this helper. Their relevant actual text was inspected locally and compared with the original-source passages available through the web reader. The Oeckl PDF was read locally; its versioned PDF URL produced a web-reader error during this helper's access, so no successful fresh web-PDF retrieval is claimed for it.

New local derivatives made from existing full PDFs:

- Etingof_etal_0901.0827.txt: text extraction with pdftotext -layout.
- ChandlerWilde_Graham_Langdon_Spence_2012_p104.png: rendered PDF page 17, visually inspected to verify the literal wording and connectedness issue in Theorem 2.4.
- Kaltenbaeck_Skrepek_2020_page4.png: rendered PDF page 4, visually inspected to recover the ≠ signs omitted by text extraction.

The existing CWGLS, Kaltenbäck–Skrepek and Oeckl .txt files were also read. PDF originals take precedence over extracted text, especially where negations or closure bars disappear. Rendering/extraction and file hashing were document-handling operations; no mathematical computation was run.

## Original chapters inspected online, full PDFs not archived

| Original author-hosted chapter | Inspected locations | Local status |
|---|---|---|
| [Hunter Measure Theory Chapter 6](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes_ch6.pdf) | Theorem 6.27, printed pp. 75–77 / PDF pp. 13–15; Theorem 6.30, pp. 77–78 / PDF pp. 15–16 | HTTPS curl to the listed www host failed with exit 35, SSL_ERROR_SYSCALL, zero transferred bytes |
| [Hunter Measure Theory Chapter 4](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes_ch4.pdf) | Theorem 4.6, printed p. 41 / PDF p. 3; Theorem 4.24, p. 49 / PDF p. 11 | HTTPS curl to the listed www host failed with exit 35, SSL_ERROR_SYSCALL, zero transferred bytes |
| [Hunter PDE Chapter 2](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf) | Theorem 2.10, printed pp. 24–25 / PDF pp. 7–8; Corollary 2.11, p. 25 / PDF p. 8 | Online original PDF text inspected; no full local download, and no direct Chapter 2 curl result is claimed |
| [Hunter PDE Chapter 3](https://www.math.ucdavis.edu/~hunter/pdes/ch3.pdf) | Theorem 3.45, printed pp. 73–74 / PDF pp. 29–30; Theorem 3.49, p. 76 / PDF p. 32 | HTTPS curl through the same author's math.ucdavis.edu host failed with exit 35, SSL_ERROR_SYSCALL, zero transferred bytes |
| [Hunter PDE Chapter 4](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf) | §4.11, equations (4.34)–(4.35); Theorems 4.27–4.28, printed pp. 112–114 / PDF pp. 24–26; Theorem 4.31, p. 116 / PDF p. 28 | HTTPS curl through math.ucdavis.edu failed with exit 35, SSL_ERROR_SYSCALL; HTTP www-host fallback returned 502 |

The attempted Hunter output filenames did not become local PDF files. No PDF checksum exists for these online-only sources. A web screenshot interface did not expose usable page-image bytes for Hunter in this session; no local page-image archive is claimed either. The chapter passages above were inspected through web PDF text, not through a search-result summary.

## Bibliography pointers only

The underlying Colton–Kress, McLean, Costabel and Schmüdgen citations, and Hunter/Oeckl's textbook pointers, were not inspected at their original cited pages. The audit deliberately distinguishes the standard theorem as stated in an inspected source from that source's own uninspected proof references.

Full-PDF archival completeness for the five Hunter chapters remains unresolved. This is recorded openly rather than treating browser availability as a local archive.

The companion STANDARD_SOURCE_AUDIT_INPUTS_20261010T1633Z.sha256 records the exact reviewed input files, archived PDFs/extractions/renderings and the three output notes. Its paths are relative to the project root.
