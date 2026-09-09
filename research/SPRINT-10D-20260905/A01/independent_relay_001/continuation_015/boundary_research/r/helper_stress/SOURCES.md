# Public sources and use boundary

The current input and its three staged reference markdown files were read after the helper recorded its own preliminary judgment in native memory. Their prior conclusions were not used as authority for the stress calculation.

## P. A. Martin, 2019

Title: *Quadratic quantities in acoustics: Scattering cross-section and radiation force*. Wave Motion 86, 63–78. paper_id=Martin-WaveMotion-2019. DOI 10.1016/j.wavemoti.2018.12.009. arXiv id: not used. Relevant identifiers: equations (15), (16), (56), and Section 5.1.

Primary author-hosted URL: https://inside.mines.edu/~pamartin/ref-paps/R144_WMw.pdf

Downloaded file: Martin2019.pdf. Complete extracted text: Martin2019.txt. Relevant definitions and derivations in Sections 2–3 and 5.1 were read. The paper uses u for a dimensionless velocity potential, real wavenumber k, and an inviscid lossless surrounding fluid. Its radiation tensor is −ρ₀c²/(2k²) times our mathematical tensor T. Its outgoing normalization is e^{ikr}f/(ikr), so f=ikF in this helper's notation. Section 5.1 explains why mixed incident/scattered fluxes require control of the second far-field term; Lemma 3 of PROOF.md supplies that control directly for the exact plane wave. No material-force theorem is imported to replace the scalar Helmholtz calculation.

## Hoai-Minh Nguyen, arXiv:1309.5734

Title: *On a regularized scheme for approximate acoustic cloaking using transformation optics*. paper_id=Nguyen-1309.5734. arXiv id=1309.5734. theorem_id=Lemma 2, pages 7–8 of the downloaded PDF.

Primary URL: https://arxiv.org/pdf/1309.5734

Downloaded file: Nguyen2013.pdf. Complete extracted text: Nguyen2013.txt. Lemma 2 and its full proof, equations (2.1)–(2.3), were read.

Complete relevant statement: for k≥0, a bounded Lipschitz open Ω⊂R³, and v∈C∞(closure Ω) satisfying Δv+k²v=0, with η the outward normal,

\[
\frac12\int_\Omega(|\nabla v|^2+k^2|v|^2)
-\int_{\partial\Omega}\operatorname{Re}[(\nabla v\cdot\eta)(\nabla\bar v\cdot x)]
=\int_{\partial\Omega}\operatorname{Re}\left[
(\partial_\eta v)\bar v+\frac{k^2}2(x\cdot\eta)|v|^2
-\frac12(x\cdot\eta)|\nabla v|^2\right].
\]

The proof multiplies Helmholtz by bar v+x·∇bar v and integrates by parts. The statement applies to the smooth auxiliary balls here. It does not assume the target mismatch has Lipschitz boundary, and no such application is made. The paper's approximate transformation-optics cloaking construction changes coefficients and gives approximate data; it is not an admissible exact obstacle pair. Our dilation identity is independently derived in Proposition 6.

## Retrieval record

The required first theorem query for momentum transfer returned four irrelevant hits; none was adopted. Public web search then found Martin's primary paper. A second theorem query found Nguyen's exact multiplier lemma; the unrelated magnetic-potential and elliptic-regularity hits were not adopted. Retrieval failure for the first query is recorded as missing relevance, not evidence of a false theorem.
