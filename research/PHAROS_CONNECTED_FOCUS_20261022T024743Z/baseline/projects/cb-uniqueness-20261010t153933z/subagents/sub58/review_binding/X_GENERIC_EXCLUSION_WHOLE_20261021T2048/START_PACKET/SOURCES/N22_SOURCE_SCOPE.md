# Exact sources, applicability, and reading scope

execution_backend: PHAROS. stage11n, round22. AUTHOR_UNVERIFIED.
The fixed main goal is the complete PROBLEM.md; the present target is only
the pointwise original-wall rank proposition in STATEMENT.md.

## Native facts and shared awareness

| Source | Actual use and reading |
|---|---|
| `2c98210dc59fde04` | Exact native statement retrieved with fact_get. Part1 supplies a finite nonzero complex tangential Taylor jet of the actual q at each original wall point. The stronger nonflatness of every phase projection is not used to assert anything about qK. |
| `edce6d1507222d53` | Exact native statement retrieved; complete part1 hypotheses and smooth outgoing skew Green identity consumed. Its proof §0, original file L300–400, read directly for the exterior Dirichlet solver, smooth boundary regularity, normal conventions and Rellich argument. |
| `ccec61f8b1a236b2` | Entire native statement read, especially parts2,4,6. Context only: actual shape/backscatter/open-dense exterior-point ranks and their precise limits. It is not adopted as an original-wall rank theorem or as a whole conormal differentiability theorem. |
| `fa824ad0821e182d` | Search hit; proof L145–180 read for the existing complete combined-field representation. That representation was not needed in the final proof. No new carrying predecessor is added from this exploration. |
| `daf802c55518691c` | Search hit and targeted term locations only; no mathematical conclusion from it is used. |
| `e069ec44db95bf21`, `56c5c4b65c66dea4` | Assignment context for the exposed-X consumer and prior accepted near-reference work. No theorem from them is used to prove the new one-obstacle rank statement. No repeated proof of the completed consumer. |

The only carrying native predecessors for a future whole submission are
`2c98210dc59fde04` and `edce6d1507222d53` at these stated scopes.
Global memory was searched for conormal shape rank, finite jets, kernel
singularity, and verification/dead-end history. The source screen and
other workers' findings are awareness, never correctness premises.

`X_CONORMAL_SHAPE_RANK_SCREEN.md` was read completely. It is sub57's
ADVICE_ONLY architecture, and the parity strategy is attributed to it.
This round's new obligation was the complete proof of its kernel and
shape interfaces, not rediscovery of the proposed strategy.

`C054_FIXED_INCIDENT_SHAPE_RANK_SCOPE.md` and
`C054_REMAINING_STABILITY_SCOPE.md` were read. Their original positive
results retain their historical status. The primary-scope note
`literature/notes/X_actual_conormal_transversality_sources_20261021.md`
was consumed as sub56's completed source review. Its Payne–Zhao and Xiong
papers concern different scalar/spectral rank statements; neither paper
is used or claimed personally read in this round. There was no duplicate
broad transversality survey.

## C054: exact original carrying text and historical review

The source is the project's own fixed Git mirror
`materials/rethlas-history-20261021/repository.git`, at commit
`5afeef3da02a27edf671e3b35f90083fd504ec03`, with historical root

`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_054/phase044/`.

| Object relative to that root | Git blob | SHA256 | Actual reading this round |
|---|---|---|---|
| `native_phase_044/P.md` | `841748361248108ca52c443463c74d85fed5f050` | `42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc` | L1–38, all §§1–3; L152–193, all appended F. Full bytes preserved as `SOURCES/C054_P_fixed.md`. |
| `verification_001/RESULT.md` | `aed535766fe81c907f0774c57ac3b67d22ddbe5e` | `1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d` | L1–58 and L126–139, including actual theorem/review identity and per-point Poisson/fixed-inverse review. Full bytes preserved as `SOURCES/C054_review_fixed.md`. |

The source proof's §§1–2 supply the complete outgoing Green construction,
transpose reciprocity, the mixed FF4 expansion, and the per-wall-point
Poisson nonvanishing argument. Appendix F supplies the fixed full
outgoing inverse with all harmonics, its source estimates and smooth
regularity. PROOF §§0,2,3 reprint the required arguments at the present
scope. Thus the new proof does not merely cite a card's claim of positive
diagonal. The source's full §3 source-center rank is read for distinction
but not substituted for original-wall controls.

The real historical review run is `20260917T234708Z_4fd6c40cb31f`, with
terminal `PROVED` and zero stated critical errors or gaps. This is the
old review's identity, not a Pharos receipt for the new result. Original
RH_MODE text is preserved as historical data only. This round performs
no old workflow, new construction, or additional component insertion.

## New narrow primary-source reading: local layer machinery

Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*,
current author-hosted PDF:

https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf

The exact fetched PDF is `downloads/Taylor_DtN_current.pdf` in this
worker's directory, and its once-extracted text is
`downloads/Taylor_DtN_current.txt`. The PDF has 112 pages. It was fetched
on 2026-10-21 UTC; no publication year or arXiv identifier is inferred
from the upload path. The presently fetched file differs in pagination
from some search snippets, so identities below refer to these bytes.

- PDF SHA256: `925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144`.
- Text SHA256: `59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72`.
- Actual reading: title/preface metadata via the primary PDF; Chapter2
  setup and §2.1, then the whole §2.2, printed pp.8–13, extracted
  L305–585. The proof of the layer connection (2.2.5)–(2.2.9) was read.
  Subsequent rough/fractal chapters were not read or used.

The exact local input is that, for a smooth compact boundary in a smooth
Riemannian manifold, the single and double layers built from the local
Laplace fundamental solution are pseudodifferential of order -1, with
the single layer elliptic and its principal symbol of magnitude
1/(2 abs(xi)_g). The Green boundary identity and an elliptic parametrix
then produce an order-one DtN with the stated principal symbol.
Locations are (2.2.1)–(2.2.9). The source uses the kernel of
`(Delta-V)^(-1)` and the outward normal of a bounded interior, giving
its single-layer symbol a negative sign. Our free fundamental kernel
solves `(Delta+k^2)Phi=-delta`; PROOF §4 derives the signs afresh.

The exterior Helmholtz transfer is proved, not assumed from the source's
bounded harmonic problem: the free-kernel expansion retains the same
order -1 part, double-layer normal cancellation is checked, only a
left parametrix is used, and transpose symmetry controls the smoothing
composition with the actual complete Lambda. The uniform O(r^-2)
remainder is proved by a frequency-annulus estimate. Taylor is not cited
as already proving our full K1/K2 or the new real rank statement.

The native theorem-search tool was queried first for smooth Helmholtz
layer orders. Its four hits were neighboring Lipschitz or harmonic/Dirac
results, and were not adopted. A second query for the smooth DtN
principal symbol returned arXiv:1406.0934 Theorem3.2 and other neighboring
results. Those papers were not read or used. The author-hosted Taylor
source was located through a narrow public fallback search. A title and
correction/version query found no directly identified erratum; this is
not a claim of exhaustive absence. No arXiv number is invented for Taylor.

## Existing shape source: exact restricted corroboration

P. Escapil-Inchauspé and C. Jerez-Hanckes,
*Shape differentiability of Helmholtz scattering problems via explicit
shape calculus*, arXiv:2011.10344v1, Theorem13, (20) and (26).

https://arxiv.org/abs/2011.10344v1

This round directly read `literature/papers/2011.10344v1.txt` L550–608,
including the theorem and complete displayed proof on printed pp.9–10.
The current arXiv landing page was checked and lists v1. The archived PDF
has SHA256 `963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9`;
the text hash is in SOURCE_HASHES.sha256. The earlier source card records
its title-page date ambiguity; it is identified here by exact version
and bytes, not as a publication final version.

The corroborating statement is the smooth scalar normal-velocity formula
`sigma' = gamma_1 U' + h gamma_2 U - grad_Gamma U dot grad_Gamma h`.
The boundary scalar is the physical normal derivative. Our Section1
derives it directly, proves the required smooth dependence, and explicitly
specifies the material pullback, zero Dirichlet reduction and same-p load.
No inference from the paper's potentially ambiguous general material
notation, density transport, or limiting Sobolev theorem is made.

The earlier Kirsch and shape-source notes were read for context; the
Kirsch paper itself was not reopened in this round and is not silently
credited as a personal full-source reading. Native ccec already retains
the actual fixed-p shape-derivative scope in its own proof.

## Evidence and operation boundary

SOURCE_HASHES.sha256 binds TASK, PROBLEM, GUIDANCE, the exact cards,
native fact files, source PDFs/text and preserved C054 proof/review.
Hashes identify full files; they do not enlarge the explicitly stated
reading ranges. The task hash is
`aa59000cd36baf3efc21d6f55dbee03350e724d2c127b715995cc7ac09d62c00`.

The work used native Pharos fact_search/fact_get, gm_search, and
search_arxiv_theorems. Publication is one native gm_add proof_attempt
with a complete evidence body and exact gm_get readback, recorded
separately in PUBLICATION.json. No fact_submit was called. The installed
`pharos` CLI was located; `pharos --version` returned the parser's
missing-command error and did not identify a version. No installed
version is claimed from that failed query. The earlier helper's stated
deployment commit is not relabeled as an independent check this round.

There were no mathematical computations, new agents, actors or Goals,
model/account changes, physical constructions, root/control edits,
other-worker private reads, messages to external recipients, or private
uploads. Local downloads were public primary sources. Apart from the
authorized native global-memory publication and required project report,
new files are confined to this worker's packet, downloads and local log.
