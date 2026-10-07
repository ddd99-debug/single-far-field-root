# Source and exposure record

RH_MODE = RETHLAS_ONLY; history-aware helper; required model policy gpt-6-astra / ultra. No model identity beyond the configured policy is inferred. No descendants, installs, runtime changes, outside-workspace file reads, B access, Git operations, Goal operations, control edits, publication, or verifier calls were made.

## Authoritative local inputs and permitted prior context

Read in full: workspace AGENTS.md; data/relay001/main.md; data/relay001/original.md; data/relay001/continuation_008.md. Read the c007 RESULT.md, RESUME.md, RESEARCH_ATTEMPTS.md and SOURCES.md. The initial combined tool output truncated a small part, so RESUME was reread separately. No prior c007 theorem is used in the helper candidate, and no prior correct/PASS label is a premise.

Read local .agents/skills/{obtain-immediate-conclusions,search-math-results,construct-counterexamples,query-memory}/SKILL.md. Native memory initialized before reasoning; all reasoning stages were appended using native memory tools. A memory query aimed at Herglotz/Cauchy regularity returned c002/c004/c005 summaries in addition to c007. This is disclosed exposure only; those earlier summaries are not mathematical premises.

## Native searches

1. The first query asked whether kernels of differences of far-field operators for two smooth compact sound-soft obstacles are regular when angular incidence is distributional. Its actual raw response is native_search_001.json. Hits concern short-range differential perturbations, flat-torus orthospectra, eigensection bounds, Robin resolvent differences, and reduced near-field interior eigenvalues. None states the desired incoming regularity theorem for two Dirichlet obstacles, and none is imported.
2. The second query asked for finite real plane-wave combinations with two nested compact regular analytic zero hypersurfaces, via approximation of spherical sinc. Returned topics were Pick interpolation, Riemann-surface harmonic approximation, binary shapes from Fourier data, and minimal hypersurfaces. No relevant theorem was returned or used. The native tool response was visible in the process transcript; no separately stored raw JSON is claimed for this query.
3. The third query asked for atomic-plus-smooth entire incidence yielding a common nonzero outgoing monopole for two nested analytic obstacles. Actual raw response: native_search_003.json. Its results concern electromagnetic polyhedra with spectral assumptions, two-dimensional penetrable corners, and resonator perturbation formulas. None is an applicable carrying result.

The first two queries were followed by web searches on relative obstacle scattering/Herglotz regularity, inside-outside duality, and compact nodal components of plane-wave sums. Those searches gave background and the primary source below. They did not supply a regularity theorem. The actual construction is proved directly by deterministic quadrature and exact implicit roots; retrieval failure is not evidence of impossibility.

## Primary literature read

Jean-Pierre Eckmann and Claude-Alain Pillet, "Spectral Duality for Planar Billiards", Communications in Mathematical Physics 170 (1995), 283–313.

- paper_id: DOI 10.1007/BF02108330.
- theorem_id: Theorem 2.2, contextual only.
- arXiv id: none identified.
- Publisher-deposited institutional source: https://archive-ouverte.unige.ch/unige:92358
- PDF download URL: https://access.archive-ouverte.unige.ch/access/metadata/9770caec-bb82-4243-9098-8a2819e1e5d6/download
- Local PDF: downloads/eckmann_pillet_1995.pdf.
- Local text: downloads/eckmann_pillet_1995.txt, extracted with existing installed pdftotext.
- Reads: complete Introduction and Section 2 through Theorem 2.2 and its scope discussion; Section 5 energy-shell definitions (5.1)–(5.4), complete Lemmas 5.1–5.2 proofs, Lemma 5.5 proof, Proposition 5.6 representation/proof and subsequent discussion; complete Theorem 2.2 proof in Section 6. A small preceding range from Section 4 appeared in the tool output but no complete Section 4 read is claimed.

Theorem 2.2, full statement in current notation: Let Omega be a standard domain. If its on-shell scattering matrix S_k, k > 0, has eigenvalue 1 of multiplicity M with eigenvectors in L^2(F_k), then the negative interior Dirichlet Laplacian has eigenvalue k^2 of multiplicity at least M; the corresponding Dirichlet eigenfunctions extend to bounded entire Helmholtz solutions on R^2.

Definitions checked in the paper: a standard domain is a nonempty simply connected bounded planar domain with piecewise C^2 boundary having finitely many smooth pieces, with corner angles bounded away from 0 and 2pi. F_k is the circle {p in R^2: |p|^2=k^2}; S_k acts on its L^2 space. The Fourier-extension map is the integral of exp(ip dot x) against an L^2 energy-shell function with the paper's circle measure normalization. Its trace on the obstacle boundary enters the single-layer formula S_k=I−2pi i L_k A_k^(-1)L_k^*, with the interior kernel projection understood.

Proof mechanism read: starting with an assumed L^2 eigenvector at eigenvalue 1, the single-layer kernel identity forces the boundary trace of its Fourier extension to vanish. The extension is an interior eigenfunction; its boundedness follows from Cauchy-Schwarz in the already assumed L^2 density. Injectivity preserves linear independence.

Applicability: the paper does not infer that arbitrary distributional incoming data lie in L^2. It starts with L^2 eigenvectors. It concerns a single planar obstacle and stronger spectral transparency, whereas the helper tests relative kernels in R^3 and allows angular measures. The paper's definitions and proof therefore do not establish the desired bridge. Its statement is contextual, not a premise of blueprint.md, and no 2D normalization is transferred into the 3D proof.

## Direct proof dependencies

The candidate proves its spherical averaging formula, tensor midpoint error, explicit numerical margins, analytic root gluing and all geometric admissibility checks. It states the elementary real-analytic implicit function theorem and identity theorem, Stone-Weierstrass density theorem, uniqueness of finite measures from continuous test functions, and fixed-frequency outgoing Dirichlet uniqueness (with its Green-flux and spherical harmonic proof mechanism). No research-paper theorem is used as a black box.

## Computation provenance

Only exact rational arithmetic was used for check_constants.py. Its actual stdout was retained in check_constants_raw.json, and the shell reported exit code 0. The computation checks constants in the analytic proof. There was no discretized scattering, no floating-point root fit, no approximate far-field equality, no numerical obstacle certificate, no formal Lean build and no axiom audit.

