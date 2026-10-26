# W7 literature helper reading ledger

2026-10-26 · helper sub2. This records reading and retrieval, not independent verification or accepted facts.

## Project and scope

The helper directory initially contained only actor configuration/logs; tasks/helper_literature.md was found at the same project's root, two levels above it. All project reads/writes remained in cb-w7-plus-q-20261026. The prior-work skill was read at the authorized deployment path /home/ddd/src/Pharos/agents/skills/main/math/prior-work/SKILL.md.

- Current PROBLEM.md: read across the initial output and a dedicated follow-up of lines 330–480, which completed the initially truncated display.
- Current INPUT_INDEX.md, expert_guidance/GUIDANCE.md, tasks/helper_literature.md: complete.
- Current W7 header of OPERATOR.md: read. Historical instructions displayed beneath it were not treated as current authorization.
- W5 supplied literature/SURVEY.md, literature/notes/W5-LITERATURE-READING.md, literature/notes/W5-correlated-parameter-interface.md: complete.
- W4 supplied notes for 2203.10270, 2305.19853 and 1105.2474: complete, followed by the new primary-text reads below.
- W5 results/main/NORMALIZED_TRANSFER_METHOD_REPORT.md and HOUSING_RESPONSE_ARCHITECTURE.md: selected visible portions concerning normalized propagation, forced defects, loading, new housing and root/consumer restrictions. The combined output truncated; no new complete reading of these reports is claimed.
- W6/W4 mathematical proofs and source foundations were not newly audited by this helper. The task's declared evidence levels are inherited context. No historical result was inserted into the fact graph.

One initial file-discovery command enumerated paths under the supplied materials more broadly than useful; no contents of actor logs or private memory were opened. Subsequent discovery was confined to the literature directories and explicitly named reports.

## Primary paper coverage

Line numbers refer to the saved text extraction, not publisher page numbers. Overlapping intervals reflect follow-up reads, not repeated extraction.

| Source | New personal coverage | Explicit limits |
|---|---|---|
| 0704.3244v1 | Complete text, lines 1–337, all eight PDF pages represented | References listed by the paper were not independently checked |
| 1504.05425v1 | Lines 1–290, 285–690, 690–780: complete 14-page paper | The quoted external Carleman, resonance-comparison and boundary-Harnack inputs were not independently checked |
| 0903.3611v3 | Introduction/model; Lemmas 3.1–3.4 and Proposition 3.5, including the missing middle of Lemma 3.4 read separately; selected Lemma 4.2 and corrected Lemma 4.3; lines 1136–1310 covering unitarity and the main theorem proofs | Not a complete paper read: Lemmas 4.1/4.4/4.5 and much of the cutoff analysis, plus §6, were not fully read |
| 2105.02058v1 | Lines 1–252 (§1); lines 250–375 (Lemma 2.1 and complete proof, beginning of Main Theorem proof) | Full Main Theorem proof, atomic applications and appendices not read |
| 1511.02376v2 | Definitions 2.1/2.2/2.4; selected Lemma 2.6/Proposition 2.7; Theorem 3.1 and proof across lines 600–825; §§4.3/4.4 statements and selected setup/proof; §5.1 and Theorem 5.1 statement, plus selected proof | Not a full-paper audit. Abstract theorem's external scattering-representation appendix was not independently checked |
| 2203.10270v2, inherited extraction | Lines 160–285 (spaces/Theorem 1.1), 635–675 (Assumption 2.1 and radiation setup), 874–930 (proof of part (i), beginning of part (ii)) | Trapping examples, full stronger-space proof and cited resolvent estimates not newly read |
| 2305.19853v2, inherited extraction | Lines 317–374, 1190–1355, 1480–1505, 1658–1809: assumptions, solution corollary, physical acoustic/load formulations, combined-field results and far-field lemma/proof | Main complex-kernel proofs, full geometric preliminary proofs and approximation sections not newly read |
| 1105.2474v2, inherited extraction | Lines 535–585, 665–694, 714–914: cofactor/Jacobian/normal setup and selected proofs; Theorem 4.5 and Corollary 4.6 proofs; Theorem 4.8 and Remark 4.9 | Lemma 4.2 proof was only partially read; not a full paper read |
| Kirsch 1993, inherited extraction | Lines 70–178 and 250–395, plus visual inspection of supplied Kirsch-1993-p83.png; online institutional scan opened for provenance | The first part of the outer-DtN construction and subsequent numerical/sensitivity sections were not fully read |
| Martinez–Nédélec, JST 2012, inherited extraction | Opening 170 text lines: introduction, geometry and beginning of main result | Not used as a proved source; no full proof read, no new note claiming otherwise |

The two complete-paper reads are Griesemer–Hasler and Duyckaerts–Grigis–Martinez. Every other note states its selective coverage.

## Retrieval and version checks

New downloads: 0704.3244v1, 0903.3611v3, 1504.05425v1, 1511.02376v2, 2105.02058v1. Each was fetched once from its exact arXiv PDF URL and extracted once with pdftotext -layout. See [source manifest](../../literature/papers/SOURCES.md) and [checksums](../../literature/papers/SHA256SUMS).

The first download/extraction batch returned a running shell session while the final extraction completed. Its subsequent readback showed exit code zero. No retrieval failure is being hidden, and no mathematical computation ran.

ArXiv abstract/history pages were checked for all eight arXiv papers with notes. Latest versions shown: the five listed above, plus 2203.10270v2, 2305.19853v2 and 1105.2474v2. The v3 correction notice for 0903.3611 was explicitly read. A targeted title/correction search for that paper, 1504.05425 and 1105.2474 located no separate later corrigendum; this is a search result, not proof of absence. No byte identity between arXiv and later published PDFs is asserted.

Inherited texts were not re-extracted. The symlinks literature/papers/W4_inherited and W5_inherited resolve only into this project's supplied materials.

## Search receipt

Shared-memory queries with an explicit project argument errored. Retrying gm_search without override on the configured project returned an empty result set. No other project was searched.

The theorem service answered four queries:

1. A complete statement about a common-vector-field deformation of two sound-soft obstacles and a quantitative derivative of their field difference.
2. A thin-neck Helmholtz resonator with a quantitative finite-dimensional forced resolvent/amplitude.
3. A scattering formula with the same physical coupling in the load, imaginary part and output.
4. A difference bound for two complete pulled Helmholtz operators and incident loads.

The early results were weak/adjacent. Query 3 returned finite-deficiency Weyl formulas (math-ph/0604013), retained as leads; subsequent primary-source web search found and checked 1511.02376. Query 4 returned unrelated elliptic-layer/conductivity comparisons, not a W7 theorem. No tool error was interpreted as mathematical absence.

Web search families included shape/domain sensitivity, common deformation and mixed differences; rough-surface first-order perturbation estimates; Dirichlet resonator widths and forced amplitudes; Feshbach/Schur reconstruction and explicit constants; Mahaux–Weidenmüller and DtN/Weyl formulas; exact-title version/correction checks. The report names remaining unpromoted leads.

Primary abstract/history screening only: 1709.01845v1, 2001.10279v1 and 1710.01518v2. They were not downloaded or used as theorem inputs. Additional snippets and adjacent sources encountered in searches were not treated as read papers.

## Outputs and boundaries

- [REPORT.md](REPORT.md): conclusions, exact applicability boundaries, five proposed probes.
- [EARLY_FINDINGS.md](EARLY_FINDINGS.md): interim handoff retained and marked complete.
- Nine source notes in literature/notes/.
- Five new PDF/text pairs, reuse links, source manifest and checksums.

No mathematical numerical/symbolic computation, recursive helper, worker assignment, worker-local-memory access, fact submission, correctness review, global-memory mutation, route-board change, or external publication was performed.
