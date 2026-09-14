# Sources and exact use

S1. R026/v008_auxiliary_uniform_radiation/RESULT.md, Git blob 6967d39f7f2bbf62a401e497d3e46086bbfd2df7. Full original bytes in sources/R026_v008_AUXILIARY_original.md. Also read from the current input commit through v009/sources/R026_v008_AUXILIARY_RESULT_original.md. Used: exact auxiliary normal polynomial, full plane trace V=e^(ibmu)+s with type(s)<=a²/b, all-l Hankel bounds, and actual local boundary solution dependence. Its old NOT_PUBLISHED text is historical, not the present remote status.

S2. R002/v001/RESULT.md, blob dbe9b032e0bba3ca2eb73c6a8e9ea00abfb710ea. Full original in sources/R002_SOURCE_original.md. Used only frozen source definitions and exact auxiliary sphere fields, not a rerun of spectral protection or roots.

S3. Current remote v009_polynomial_jet_radiation/RESULT.md at fb2e92b5d35c77073ee0206e4d95d503d78a8562, blob c842b5ac9e7efc980d411a7b526bd66d96647b2a. Connected GitHub reads: /response/turn660, /response/turn661, /response/turn662. Entire content recovered by overlapping reads; /turn662 fills the truncated finite-order identification paragraph. Used: actual strong finite-parameter analyticity, exact boundary-coefficient identification, and finite-dimensional full-zero-set curve selection. This remote original is not copied into the new core; it remains fully readable at its immutable repository path. The separate user-supplied v009 blob dddd208c0e9d7fba547d60bef29b53078162321d and its full ZIP are preserved, not identified with S3.

E1. NIST DLMF 14.12.7, integer degree and order zero: Laplace integral for Legendre polynomials. https://dlmf.nist.gov/14.12 . Only its polynomial bound is used; the exact Legendre coefficient/type equivalence is proved here.
E2. NIST DLMF 5.11.3: Stirling factorial growth. https://dlmf.nist.gov/5.11 . Used for (l!)^(1/l)/l -> 1/e.
E3. Bierstone and Milman, Semianalytic and subanalytic sets, Publ. Math. IHES 67 (1988), pp.5-42, Theorem 0.2 (printed p.6). https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf . Its compact lifting/rectilinearization statement was checked in the parsed primary text in this batch. The web screenshot attempt for PDF page index 2 failed with cache miss; no successful visual verification is claimed. Applied only to the finite-dimensional semianalytic set {J=0,x²+y²>0}, not an infinite-dimensional shape space.
E4. NIST DLMF 10.49.1, 10.49.6, 10.49.17-18. https://dlmf.nist.gov/10.49 . The finite Hankel and positive-square formulas underlying S1 were read; no new low-mode computation was used as an all-mode argument.

New proofs are author candidates. No global priority claim, independent audit, local RH, or PDE numerical certification is made. Web formulas and source identities are not substitutes for the complete new analysis in RESULT.
