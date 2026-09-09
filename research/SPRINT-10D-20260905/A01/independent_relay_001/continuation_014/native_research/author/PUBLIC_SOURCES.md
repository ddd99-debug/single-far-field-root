# C014 public-source register

Read after the native preliminary judgment. No retained project proof was requested or imported. Sources are primary publications or primary mathematical reference pages.

## Kirsch 1993 — research context, not a dependency of the winding theorem

- paper_id: Kirsch1993
- Title: The domain derivative and two applications in inverse scattering theory
- Journal: Inverse Problems 9 (1993), 81–96
- DOI: https://doi.org/10.1088/0266-5611/9/1/005
- Primary copy: https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf
- theorem_id: Theorem 2.1
- arXiv id: not applicable
- Local PDF/text: data/relay001/continuation_014.refs/downloads/Kirsch1993.pdf and Kirsch1993.txt.

The set-up uses a \(C^2\) boundary \(\Gamma=\partial\Omega\) of a bounded connected obstacle, fixed \(k,d\), and the physical coefficient-one plane-wave exterior Dirichlet solution \(U\in H^1_{\mathrm{loc}}\). For real \(a\in C^2(\Gamma;\mathbb R^3)\), the derivative of its far field under \(\Gamma_\varepsilon=\{x+\varepsilon a(x):x\in\Gamma\}\) exists uniformly in observation direction and is the far field of the outgoing Helmholtz solution with trace \(-(a\cdot\nu)\partial_\nu U\).

Section 2's proof was read through its fixed-domain pullback, exact outer Dirichlet-to-Neumann operator, and differentiated boundary trace. It supports the local deformation calculation. An injective derivative does not establish a unique global fiber. No connected-obstacle restriction from this source is inserted into the winding theorem.

## Ikehata 2012 — diagnostic supersolution method

- paper_id: Ikehata2012
- Title: On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation
- Journal: Inverse Problems 28 (2012), 035007
- DOI: https://doi.org/10.1088/0266-5611/28/3/035007
- arXiv id: 1912.05139v1
- Primary URL: https://arxiv.org/abs/1912.05139
- theorem_id used for diagnostic comparison: Lemma 2.1
- Local PDF/text: data/relay001/continuation_014.refs/downloads/Ikehata1912.05139.pdf and Ikehata1912.05139.txt.

Complete lemma: let \(k_0>0\), and let \(v\in C^2(\Omega;\mathbb R)\) be strictly positive with \(\Delta v+k_0^2v\le0\) on the open ambient domain. If \(U\) is bounded, open and connected with \(\overline U\subset\Omega\), \(0<k\le k_0\), and \(u\in C^2(U)\cap C(\overline U)\) satisfies \((\Delta+k^2)u=0\) and \(u=0\) on \(\partial U\), then \(u=0\).

The proof divides by \(v\), using
\[
\operatorname{div}(v^2\nabla(u/v))=v\Delta u-u\Delta v,
\]
and applies the maximum principle. The statement, proof, surrounding obstacle definitions, and appendix were read. Positivity on an ambient neighborhood and the differential-inequality sign are essential. Neither is supplied by the original target; the physical modulus has the opposite sign away from zeros. This result is not imported into PROOF.md.

## DLMF — bounded helper's special-function identities

- paper_id: NIST-DLMF
- arXiv id: not applicable
- theorem_ids: 10.49.6 with 10.49.1; 10.50.1; 10.60.7.
- Primary URLs: https://dlmf.nist.gov/10.49.E6 ; https://dlmf.nist.gov/10.50.E1 ; https://dlmf.nist.gov/10.60.E7 .

The helper's report gives the complete formulas, arguments, outgoing convention, convergence checks and independent derivation of its magnitude inequality. These support only its physical sphere calculation. Its attempted TeX downloads returned HTTP 403; no downloaded TeX file is claimed. The primary HTML equations were read through the web tool.

## Excluded claimed solution

The primary page https://arxiv.org/abs/1610.03237v8 states that Genqian Liu's paper is withdrawn and that its main proof has a gap. Only that current status page was read; no theorem from the paper is used. A search-result abstract claiming uniqueness was not accepted as mathematical evidence.

## Search outcome

Native theorem searches were made for the physical shape derivative, original fixed-plane zero boundaries, the phase-lift lemma, and the spherical-shell deformation obstruction. Returned multi-incidence, electromagnetic, penetrable-corner and unrelated spectral theorems did not match the hypotheses. Raw saved responses and web results are under logs/relay001/continuation_014. Retrieval failure was treated as missing support, and the subsequent arguments were derived directly.
