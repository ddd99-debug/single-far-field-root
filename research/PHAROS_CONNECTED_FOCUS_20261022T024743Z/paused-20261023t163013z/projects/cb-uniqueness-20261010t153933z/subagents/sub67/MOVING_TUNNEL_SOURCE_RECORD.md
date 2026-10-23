**Primary-source and search record — moving-housing transfer, 2026-10-23 UTC**

Advice provenance only. The task was a bounded literature search, not an audit or derivation of the current R42 proof. The prior-work skill was applied narrowly; its broader dispatch/truth-store workflow was superseded by the explicit no-actors/no-facts assignment. Current GUIDANCE's do-not-cite/superseded passages were checked. None of the following sources was imported as a project fact.

**Reuse and actual reading.** Existing notes `1302.2865.md`, `1504.05425.md`, `1709.00894.md`, `2301.11729.md`, and `arseniev-2001-helmholtz.md` were read before selecting sources. Their PDFs/text were reused, with no re-extraction or duplicate download. Arsen'ev's original paper was not newly read this round and is not a new carrying source. All paths below are relative to the project root.

| Source/version | Original passages read in this round | Local document |
|---|---|---|
| Abatangelo–Felli–Terracini, arXiv:1302.2865v1, 12 February 2013 | Saved text 1–430; 635–708; 1200–1515; 1515–1815; 1850–2005. This includes hypotheses (1)–(6), Theorem 1.3, the receiver Lemma 2.6, the projection normalization of Proposition 3.3, full-cell identification in Propositions 3.4–3.6, Proposition 3.8, and most of the final Proposition 3.9 matching. The intermediate omitted lines and Part I's cited proofs were not independently audited. | `literature/papers/1302.2865.pdf` and `.txt` |
| Duyckaerts–Grigis–Martinez, arXiv:1709.00894v1, 4 September 2017 | Saved text 65–220 and 230–382: geometry, simple eigenvalue/nodal hypotheses, Theorem 2.1, reduction and boundary resolvent comparison, Proposition 4.1. No whole-proof audit claimed. | `literature/papers/1709.00894v1.pdf` and `.txt` |
| Duyckaerts–Grigis–Martinez, arXiv:1504.05425v1, 21 April 2015 | Saved text 609–726, §6: full transverse series, positivity, comparison and final contradiction. Reused to understand the exact mechanism cited by the excited-state paper, not added as another new lead. | `literature/papers/1504.05425v1.pdf` and `.txt` |
| Abatangelo–Ognibene, arXiv:2301.11729v2, 31 August 2023 | Saved text 1–85, 242–286, 1040–1127, 1280–1340: actual capped geometry, multiple-eigenvalue quadratic form, full proof of the cell energy limit Theorem 2.8 and the restricted-form identity Lemma 3.4. | `literature/papers/2301.11729.pdf` and `.txt`; PDF banner is v2. |
| Duclos–Exner–Meller, arXiv:funct-an/9709001v1, 10 September 1997 | Saved text 1–392 and 988–1124: exact strip metric, analytic/decay hypotheses, Theorems 2.2–2.3, momentum-space mechanism, full complementary resolvent and weighted estimates in §5. Other sections were located, not fully read. | **New:** `literature/papers/funct-an_9709001v1.pdf` and `.txt`; 30 pages. Download: https://arxiv.org/pdf/funct-an/9709001v1 |
| Delitsyn–Grebenkov, arXiv:2001.07060v1, submission record 20 January 2020 | Saved text 1–196 and 282–703, covering all substantive text of §§1–4, apart from the figure/caption block. Formulation/Theorem 2.1, all modal interface equations, Schur elimination and operator estimates were read. The record is for this preprint; not a certification of its resonance theorem. | **New:** `literature/papers/2001.07060v1.pdf` and `.txt`; 9 pages by pdfinfo. Download: https://arxiv.org/pdf/2001.07060v1 |

The latest arXiv abstract/history pages were checked live for 1302.2865, 1504.05425, 1709.00894, funct-an/9709001, 2001.07060 and 2301.11729. They list only v1 except 2301.11729 (v2). Targeted erratum/correction queries returned no relevant correction notice; this is not a guarantee that none exists.

The retrieved 2001.07060v1 PDF has the v1 banner and a March 13, 2022 typesetting/footer date. That date is not treated as an arXiv revision. The author-hosted published article has the longer title *Resonance scattering in a waveguide with identical thick perforated barriers*, Appl. Math. Comput. 412 (2022), 126592, DOI https://doi.org/10.1016/j.amc.2021.126592. Its publisher/author-page formulation and method excerpts were checked, but local author-PDF download failed with curl SSL error 35. No published/preprint byte equivalence is claimed. The method formula cited in the advice is preprint (28c), which retains the thickness w; its later §4.2 estimate prints a factor without w, so that printed bound should not be transplanted as a parameter-uniform estimate.

**Additional primary near-miss, not a shortlisted carrying paper.** R. R. Gadyl'shin, *Existence and asymptotics of poles with small imaginary part for the Helmholtz resonator*, Russian Math. Surveys 52:1 (1997), 1–72, [primary PDF](https://www.mathnet.ru/php/getFT.phtml?jrnid=rm&paperid=806&what=fullteng), DOI https://doi.org/10.1070/RM1997v052n01ABEH001736. Read the introduction pp.2–5 and selected original passages pp.29–31, 50–52, 65–68 through the web PDF reader. The introduction explicitly fixes an ideally thin wall with a shrinking aperture. §1.4 gives the Dirichlet single-layer setup; §2.3 treats a double Neumann eigenvalue; §2.5 reports simple Dirichlet pole asymptotics and comments on planar multiplicities. The first mismatch is the zero-thickness aperture, before any moving finite-length-neck normalization. Its uniform spectral-parameter/remainder language must not be relabeled uniform moving geometry. Both direct MathNet download attempts failed with SSL error 35; no local PDF or complete proof reading is claimed. The PDF could be read through the web tool, so this was a download failure, not evidence of absent literature.

**Search procedure and exact main queries.** Shared memory was searched first for Helmholtz resonators, thin-neck tunneling and Duyckaerts/Martinez. It exposed the existing N27 full-transfer attempt and related architectural notes; these were awareness, not new facts. Two theorem-service queries answered normally but returned mostly unrelated theorems:

1. `Dirichlet Helmholtz resonators with thin necks have exponentially small resonance widths and normalized transmission asymptotics uniformly under smooth geometry perturbations.`
2. `The eigenfunction transmitted through a shrinking Dirichlet tube converges after exponential normalization to the product of junction cell constants and a singular limiting field, uniformly with respect to a compact family of curves and junctions.`

The first included an all-orders effective-Hamiltonian theorem for magnetic waveguides (1710.01518); this was not promoted to a relative exponential theorem or downloaded. The second returned small-slit/Steklov and unrelated convergence theorems. Neither search was an outage.

Web search batches used the following concrete queries, followed by exact-title/version/proof retrieval. Domain-restricted arXiv searches were supplemented by primary author/publisher copies. Search results from aggregators, engineering experiments and generic pages were not used as mathematical evidence.

- `site.arxiv.org Helmholtz resonator thin neck exponentially small resonance widths Duyckaerts Martinez`
- `site.arxiv.org Dirichlet thin tubes tunneling multiple eigenvalue resonator asymptotic`
- `site.arxiv.org curved thin tube exponential tunnelling uniform geometry resonances`
- `site.arxiv.org "Helmholtz resonator" "neck"`
- `"Helmholtz resonator" multiple eigenvalue thin neck asymptotics` (arXiv filter)
- `"tunneling" "curved" "tube" Dirichlet` (arXiv filter)
- `"Helmholtz resonator" "uniform" Martinez` (arXiv filter)
- `Dirichlet curved tube tunneling exponentially small resonances uniform asymptotics paper`
- `"Helmholtz resonator" "multiple" eigenvalue Gadylshin`
- `"Hislop" "Martinez" "Helmholtz" resonator`
- `"thin" "curved" "tunneling" Borisov Exner`
- `"thin Dirichlet" "uniform" "tunneling"` (arXiv filter)
- `"Helmholtz" "resonator" "curved" mathematical`
- `"Resonance scattering in a waveguide with identical thick perforated barriers"`
- `"tunneling" "multiplicity" "waveguide" Borisov` (arXiv filter)
- `"Scattering resonances of a Helmholtz resonator" pdf Hislop Martinez`
- `"Existence and asymptotics of poles" Gadylshin Dirichlet 1997`
- `"Dirichlet" "tunneling" "uniform" "curved" mathematics`
- `"Helmholtz resonator" "parameter" "uniform" geometry`
- `"tunneling" "multiple eigenvalues" "thin"`
- `"Singularity of eigenfunctions" "uniform" "domains" Abatangelo Felli Terracini`
- `"Helmholtz resonators" "curved neck"`
- `"Dirichlet" "tunneling" "compact family"`
- `"thin tubes" "exponentially" "uniform" scattering resonances`

The remaining four searches appended erratum/correction terms to 1302.2865, the excited-width title, the curvature-induced-width title, and the thick-barrier title. Hislop–Martinez 1991 was located bibliographically but not obtained/read as a new primary paper; no theorem from it is independently credited. Two-dimensional engineering curved-neck papers and ground-band/graph limits failed the requested interface at screening and were not accumulated into a bibliography.

**Precise negative finding.** This bounded search did not find a theorem that simultaneously covers a compact smooth moving housing/entry/curved-route family, the actual circular and rounded channels, full finite cavity multiplicity, the prescribed original source and outgoing background, and an error controlled after the tunneling exponential is removed. The closest separate pieces are accurately scoped in the advice. No impossibility or novelty claim follows.

**Documentary hashes.** The accompanying `MOVING_TUNNEL_PAPERS.sha256` binds all reused/new PDFs actually consulted and the new extracted texts. Hashing, PDF metadata and text extraction were documentary operations; no mathematical computation was run. No shared survey, global-memory entry, native fact, worker packet, protected/frozen input or actor state was changed.
