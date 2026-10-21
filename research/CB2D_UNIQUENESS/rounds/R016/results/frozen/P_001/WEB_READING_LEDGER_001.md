# Actual external reading and non-use record

No theorem-search MCP service was called. The old denial was not retried.
Only the built-in web tool was used, under the current primary-source web
authorization. No paper theorem was imported from search results.

## Background search

The two actual queries were:

1. `Schiffer conjecture nested sound soft obstacles single plane wave uniqueness two dimensional nodal domains`
2. `inverse obstacle scattering single incident plane wave nodal lines current phase uniqueness`

The response included abstracts/snippets on polygonal uniqueness, local or
small-domain hypotheses, a claimed 3D result at arXiv:1610.03237, positive
supersolutions, and other background. These were inspected as discovery
output only. No linked research paper was opened, downloaded, or carried.
In particular the claimed 3D abstract is not a proof of the frozen 2D target,
and no success or failure claim about that paper enters this stage.

## Primary formula sources actually opened

| Source | Actual scope | Use and proof boundary |
|---|---|---|
| https://dlmf.nist.gov/10.8 | Section text, complete formula 10.8.1, definitions and domain n=0,1,..., principal logarithm; derivation note and neighboring formulas | Cross-check of integer Bessel series. Needed formula rederived in DISK_CERTIFICATE_DERIVATION_001; no book proof claimed read. |
| https://dlmf.nist.gov/10.4 | H^(1)=J+iY, H^(2)=J-iY and signed integer orders | Convention check against original physical fundamental solution. |
| https://dlmf.nist.gov/10.5 | Wronskian formulas and note deriving them from Abel's identity and limiting forms | W(J,Y)=2/(pi x) rederived from ODE plus leading terms. |
| https://dlmf.nist.gov/10.2 | Initial output followed by targeted read around lines 98; definitions 10.2.2, 10.2.3, integer limit 10.2.4, branch domains and positive-real reality; outgoing asymptotic definition 10.2.5 | Exact functions in disk computation. Uniform series differentiation and integer-limit calculation given locally. |
| https://dlmf.nist.gov/5.4 | Targeted output including psi(1)=-gamma and psi(n+1)=H_n-gamma | Normalization of integer Y series; recurrence and Euler-limit derivation given locally. |

Formula identifiers, complete used statements and proofs of the specialized
claims are in DISK_CERTIFICATE_DERIVATION_001.md. The cited Olver/Watson books
were not downloaded or inspected. No external inverse/existence theorem
has an acceptance status in this work. The NIST page definitions are not
substituted for a source-matching theorem or a spectral certificate.
