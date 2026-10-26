# Helper 4 exact read ledger

Date: 2026-10-24. Project root for all relative paths below:
`/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024`.

This is a targeted reading/exploration receipt, not independent mathematical verification. Hashing/downloading a file is not counted as reading it. The helper's own home had no PROBLEM.md; the assigned task and HELPER_COMMON explicitly identified the project root, where the fixed statement was then read. No other project or old runtime home was inspected.

## Project sources

| Path | SHA-256 of bytes inspected | Actual reading |
|---|---|---|
| `tasks/helper4.md` | `b0431ce05a7cc8aa9916e836a48e9f2842ba2afe149bd3200e0b43b055e79b24` | Full assignment |
| `tasks/HELPER_COMMON.md` | `f24387d6dab73e8e957a244763a9f64cea07d0e857c1a6dc448c108872febb52` | Full |
| `PROBLEM.md` | `734dbab00330c97e2a0fe7845281f1c29e10b9993a83b9fca269eaa619557d8c` | All 343 lines, reread in bounded slices after initial combined output |
| `INPUT_INDEX.md` | `b967d558f238c1f57e7247106a83e4f4659aca3d6c6a9ae741f25be2055c610d` | Full; index entries are not receipts for referenced files |
| `control/EXECUTION_CONTRACT.md` | `755b8876ecbc945260332733c3bf954b9d09bbcd9b13522311497e94c043bddb` | Full, interpreted with helper-specific no-Goal/no-dispatch boundary |
| `expert_guidance/GUIDANCE.md` | `9e0f119284e80013b46b40e19ecf527fad6f77fe381e153662597d4e0be9c759` | Full including do-not-cite section |
| `OPERATOR.md` | `0b47ae2a464cee8fc77ff9073942b377d5a2d58a464f388984951f8e8de6d6f3` | Current W4 activation and first 25 lines explicitly reread; historical tail was partly exposed in truncated combined output and is not claimed read |
| `materials/history/W3/files/math/frozen_001/SUBMITTED_STATEMENT.md` | `68cceff1904b344067cca463b24772dac171343a877798ee13373e2d688c0ff3` | Full, including inherited W1/W2 scope and conditional diagnostics |
| `materials/history/W3/files/coordinator/RESULT.md` | `cdcda0db8d1c08ec154f0506213770c65874f97d1526707d0dad082e565b5945` | Full; report of public review is a source statement, not a new review by this helper |
| `materials/history/W3/files/math/frozen_001/author_001/PROOF.md` | `fc55a6c579ec56db20a0c555c5a5f15371485e633c0448c8c25952499c19cade` | Lines 1–115 and 280–361: introduction/dependency boundary, full §1, initial strong-ratio discussion, §§7–9. Headings searched elsewhere. Not a full-proof read |
| `materials/history/W3/files/math/frozen_001/author_001/ENTRY_AND_CUMULATIVE_BUDGET.md` | `af35fdffb004360117c703d3713280b716b1b737d8a8f8b9ba189f17ca8652db` | Full |
| `materials/history/W3/files/math/frozen_001/author_001/STATE_PRICE_TABLE.md` | `9529a3809e5e1fa5974291011afd03a3abc0919465472221148d8d3485c324b8` | Full, especially final transport/lift/resolvent factorization |

The prior-work skill was read at
`/home/ddd/src/Pharos/agents/skills/main/math/prior-work/SKILL.md`.
Only the bounded helper literature workflow was applied; task prohibitions on SURVEY/ROUTES edits, delegation, Goals, and theorem submission prevailed.

Unfinished historical cursor: author001 PROOF lines 116–279 and 362–402 are not claimed fully read. W3 INDEX, FREEZE_BINDING, both DEPENDENCIES/PERSONAL_READING ledgers, PARAMETER_WINDOW, author002 proof/tables, the full PUBLIC_FINAL_RESPONSE, W1/W2 proofs and their carrying historical sources were not independently read in this helper assignment. Their scope is inherited only as stated by the read W4 statement/index and W3 submitted statement. The raw attachment was not separately read; its complete text was read in PROBLEM.md. No claim of full historical binding/verification is made.

## Downloaded literature and actual sections

Each PDF was downloaded once successfully into `literature/papers/`; text was extracted once using `pdftotext -layout`. Only the listed ranges of extracted text were read. Search-result snippets and table-of-contents scans are not counted as a full paper read. All six papers have separate notes in `literature/notes/`.

| PDF path | PDF SHA-256 | Text SHA-256 | Actual text ranges / content |
|---|---|---|---|
| `literature/papers/1105.2474v2.pdf` | `646dab8e6d98bbad4f4736996c33e8acfe4e00fb38691242bba3210b58331f75` | `9af423a41116b91332f15a6841e267bf6d2210066ead14838fd96ad9e6399898` | `.txt` lines 425–575, 669–945, with 804–918 reread: pullbacks, material/shape distinction, Jacobian and normal statements, Thm. 4.5 proof, Cor. 4.6 proof, Thm. 4.8, acoustic examples. Lemma 4.2 proof only its beginning; earlier definitions and §5 not fully read |
| `literature/papers/2203.10270v2.pdf` | `3016b48b41633462b4e8b5da7c42ff88c59904e7aa021119eaf54c99fe630510` | `6de51482597d2d8c853aa388a6e17459f96fe5c7611ef6c5469fdb34c3d99de3` | `.txt` lines 160–283, 635–653, 874–943: full-DtN setting, Thm. 1.1, Assumption 2.1, weak-space proof and beginning of stronger-space proof. Trapping examples located by search but not fully read |
| `literature/papers/2305.19853v2.pdf` | `115256c0866f807b92effc4eddcaba8e8ade08a6c9c6160488dea8ecbc8b9f6f` | `b79c090c9beae61bb9c81a51bb01d5f16e100a77f97891f2d85a86668052dc97` | `.txt` lines 317–374, 1190–1355, 1480–1515, 1658–1735, 1754–1809: geometric assumptions, Cor. 3.3, full acoustic/combined-field setup, Assumption 4.4 and Thm. 4.5 statement, Cor. 4.8–4.9 and proof, Lemma 4.10 and proof. Main kernel proofs and UQ applications not fully read |
| `literature/papers/2501.03719v2.pdf` | `ec4f81e045717e7fca1c2aa11e912230e26f2c154c10747484f86b2cf0a1ec2b` | `e82c3428de1811ff4f157d7529b4f0ec788cda977800881780b8ad8abc734e34` | `.txt` lines 124–245, 335–528, 1275–1396: complete-exterior/flow definitions, Thm. 3.3 and first-derivative proof portion, scalar second-order formulas and conclusion. Full higher-order induction and other boundary-condition proofs not read |
| `literature/papers/Ivanyshyn-Kress-Serranho-2010.pdf` | `5e3e3e74bc12ab68934d46f7b660d799d2c9fa2d4652b650b8e5176686dcec60` | `64a0f21d7dd4806764886067277a383a167942efd7fd090f5d29a701ccf27429` | `.txt` lines 247–320 and 398–578: physical-area density, shape kernels, Thm. 3.2, complete §3.2 including Thm. 3.3 proof, Cor. 3.4, Remark 3.5 and 2010 convergence limitations. Publisher PDF initial model/introduction also read through browser; §4 numerical examples not fully read |
| `literature/papers/2610.14888v1.pdf` | `7c6434a90641b0a0ae91857a13591d3156f13acba2fccfe251a56299c6a7e303` | `ec966809f4c4f4b82b9840fa15018586b5b8fa91236bfb9d9090802feaa42c8a` | `.txt` lines 171–214 and 676–840: topology/compact-family assumption, Calderón block and Thm. 3.1, Prop. 3.1 and initial proof. Remaining block proofs, Appendix extension estimate and Maxwell parts not fully read. Text extraction emitted a font-type warning; displayed mathematical content was usable |

ArXiv abstract/version pages were checked on 2026-10-24: 1105.2474v2 (2012-03-01), 2203.10270v2 (2022-09-20), 2305.19853v2 (2024-07-07), 2501.03719v2 (2025-03-21), 2610.14888v1 (2026-10-10). Huygens paper was downloaded from the publisher DOI PDF. No claim is made that arXiv and publisher editions of the other papers are identical.

## Search record and failures

- `gm_search(project=cb-w4-halving-20261024, query="shape derivative directional curvature resolvent source transport continuation Costabel")` returned `Error executing tool gm_search`. This is not evidence that shared memory has no relevant result. No global-memory write was attempted; main must distill this report if useful.
- Primary semantic arXiv query: shape derivatives expressed as the inverse boundary operator applied to source derivative minus operator derivative acting on the solution. It returned an elastic-scattering domain-derivative result and unrelated hits. The elastic paper was not downloaded or relied upon. Web search supplied the exact acoustic sources.
- Web query families: acoustic obstacle second shape derivative / nonlinear continuation / Newton convergence; shape holomorphy and resolvent dependence; source/shape differentiation; tangential-cone and Newton assumptions; second-degree Newton; Huygens coupled shape-density equations; single-frequency versus multi-frequency recursive linearization.
- Explicit current/correction queries used the seed arXiv number, the older holomorphy title, the shape-Taylor title, and the Huygens DOI with `corrigendum` or `correction`. They surfaced the 2026 Calderón paper, which was then downloaded and inspected. No separate corrigendum surfaced in these searches; this is a search receipt, not proof that none exists.
- Leads located but not fully read: Kress–Lee 2011 second-degree Newton paper; Hohage's regularized Newton papers; KIT text on nonlinear impedance/domain derivatives; time-domain scattering derivatives; multi-frequency continuation; frequency-explicit shape-holomorphy preprints. None is cited as proving a W4 budget statement.
- The first Huygens repository PDF download failed with `SSL_ERROR_SYSCALL`; a second repository webpage returned an access-denied page. The normal publisher open-access PDF download then succeeded. No access control was bypassed.
- No inspected paper supplied the actual fixed-D0 unit-weight control/transport/geometry comparison. This is a scoped reading outcome, not a universal literature-absence or impossibility claim.

All derivative/cancellation formulas in TRANSFER_NOTE.md are explicitly unverified proposals for worker checking. No numerical or symbolic mathematical computation, theorem submission, independent review, recursive actor, Goal, external publication, or historical native-registration replay was performed.
