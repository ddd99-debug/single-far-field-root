# Source, domain and history scope

execution_backend: PHAROS
status: AUTHOR_UNVERIFIED; no native submission; no new fact_id

## Native correctness inputs actually used

| fact_id | Actual use | Boundary retained |
|---|---|---|
| e069ec44db95bf21 | Distinct original CB pair has no exposed common wall; finite transverse exposed circles; local common-fluid quadrant is E; both exclusive sectors; common material ball; actual common jets | No hidden equality, no finite hidden decomposition, no analytic material continuation |
| 4cd51a75ed22d09d | Entire variational E_j on bounded O_j, actual u_j in E_j, finite dimension; complete zero-extension source convention | Every multiplicity and component; no global H^2 or nonresonance |
| 2c98210dc59fde04 | Read full native statement for the finite-real-phase/full-jet scope audit | Not used to assert convergent physical wall jets or entire actual U |
| 97a3c2ad3e87809a | Read full native statement for the all-rational-angle entrance and forced-jet limits | No restriction to an orthogonal circle; no kernel upper bound inferred |

The native statements were obtained with fact_get, and targeted fact_search
was run before the new argument. Global-memory searches included the new
architecture/constant-norm/source-image terms and verification records.
The returned old source/relative-channel findings did not supply the new
trace or constant-norm argument. Relevant verdicts remained awareness
only; no unverified finding was used as a premise. Prior local memory
confirmed that the source Schur and spectral-leakage tasks must not be
repeated.

## New external input, precisely delimited

Alano Ancona, *A note on the Rellich formula in Lipschitz domains*,
Publicacions Matematiques 42(1) (1998), 223–237.
DOI: [10.5565/PUBLMAT_42198_12](https://doi.org/10.5565/PUBLMAT_42198_12).
[Publisher article](https://mat.uab.cat/pubmat/fitxers/download/FileType:pdf/FolderName:v42%281%29/FileName:42198_12.pdf).
[Repository record](https://ddd.uab.cat/record/13900?ln=en).

Actual read: all 15 published pages, including the coefficient/normal
definitions, boundary-Harnack and approximation mechanism, Theorem 1
and its proof, and Section 5 Corollaries 1–3. The carrying call is ONLY
the L2 weak conormal property for v in H^1_0(Q), Delta v in L2(Q), and
the generalized Rellich identity, as stated in PROOF.md Section 2.
Its estimate is derived there from the identity. The printed forcing
norm after Corollary 1 has a boundary/domain subscript inconsistency;
it is not used as printed.

Applicability:
- Q is a small bounded Lipschitz truncation of a smooth face or
  curvilinear transverse dihedron, not the whole potentially irregular O_j.
- eta e_j has zero complete Q trace and Laplacian in L2.
- The external principal operator is Delta, so the Helmholtz term is
  part of the L2 forcing; no wrong-sign maximum principle is imported.
- Real and imaginary parts are treated separately.
- Weak conormals use the Green functional and outward normals specified
  in the proof; no regularity at hidden intersections is added.
- The full local Green law accounts for edge flux, and the final
  exposed density is zero extended in L2.

Search history: Matlas was called for two conormal/Rellich formulations
and once for the exact Ancona title. No exact Ancona theorem was returned.
The fallback public search found the primary published paper. The first
ICMAT download failed with an SSL error; the journal download succeeded.
There is no fabricated arXiv identifier or theorem-search match. The
published version is the one used; no arXiv revision is involved.

Saved once:
- downloads/Ancona_1998_Rellich_Lipschitz.pdf,
  SHA256 6e9265d050ea960237b328e2fc3f9d8bd45dbdf6449dc45c819d84de5117389e.
- downloads/Ancona_1998_Rellich_Lipschitz.txt,
  SHA256 eef74ef781d22077cedfd73ed25276903d9c51865d86ca0925b5f8166b8d9e7b.

Suggested metadata if main later releases the complete gate:
{
  "key": "AN98",
  "authors": ["Alano Ancona"],
  "title": "A note on the Rellich formula in Lipschitz domains",
  "year": 1998,
  "doi": "10.5565/PUBLMAT_42198_12",
  "paper_id": "DOI:10.5565/PUBLMAT_42198_12",
  "theorem_id": "Section 5, Corollaries 1–2 and intervening conormal paragraph",
  "cited_for": "L2 weak normal traces and Rellich identity for localized H1_0 functions with L2 Laplacian on Lipschitz truncations",
  "grounding": "Matlas exact-title and theorem searches attempted; primary published PDF read as fallback; no arXiv id located"
}

## Historical source cards and original scope

Read fully in this round:
- control/launch-20261021/GENERAL_X_NEW_ARCHITECTURE.md;
- X_HISTORY_AUDIT.md;
- X_OVERLAP_MONODROMY_INTERFACE.md;
- RESTORED_C084_RECOMBINATION_INTERFACE.md;
- C093_C095_POSITIVE_REUSE.md.
These are main/advice cards, not native fact substitutes. The old
X_HISTORY statement that the global N/X entrance was not yet registered
is superseded by the actual native e069 statement.

Also read:
- the original C093_SUBMITTED_STATEMENT_REQ1.md in the preservation package;
- R019.md, lines 1960–2028, comprising the complete remote-return formula,
  the joint compact degree equation, and the original-plane physical
  identification of Module IV;
- current PROBLEM.md and expert_guidance/GUIDANCE.md;
- both launch/history START_HERE files, for continuity and scope.
The complete 2044-line R019 proof and its fresh/revision review chain were
NOT independently reread here. Their broader mechanism and review
coverage are attributed to the explicitly read positive-reuse card.
Its original submitted author's UNVERIFIED label is not used to
override the historical fresh correct and subsequent revision reviews.

Exact R019 stress test:
D_1=A union C and D_2=B_c union C, with nested central ball-like A,B_c
and a fixed finite separated torus collection C. Same k,d, coefficient
one, full FF4 and every material response are retained. The local
analytic double-wall section, same-plane actual CFIE illumination and
joint degree/compact-tail feedback are genuine parts of that historical
construction, not failed attempts or freely loaded densities.

On the central material the complete exterior source identity is
p=S_boundary(B_c) q_Bc+S_boundary(C) q_C. Its common remote wall
components are absent from the opposite bounded eigenspace trace.
Thus deleting them changes the input to
p-S_boundary(C)q_C=g, the local returned illumination. The current
CB argument uses e069 to exclude precisely those common exposed
components. Separately, its connected-complement proof uses connected
material/exterior and a nonexposed patch on each complete original
wall. The disconnected historical configuration does not satisfy these
steps: a complete central wall still separates space.

C084's recovered original result allows complete filled-component
recombination and full relative-source cutoff. For the current CB
pair its one active filled component only permits the two original
endpoints. It supplies neither equality in hidden fluid nor arbitrary
patch exchange. T030 connected support/real cutoff rigidity and C088
full-source criteria are recognized historical inputs, not claimed
as new results in this round.

## Objects never changed

The incident p and d, complete original boundaries, all O_j, all hidden
values, all eigenspace multiplicities, and all PSD cross terms remain.
The only kernel quotient contemplated in the task is computed here:
the map's zero-image kernel is zero in this scope. This does not
remove any original resonance by assumption or invoke an inverse of
an exterior single-layer boundary operator.

The entire extension belongs to A^(1/2)g only. It is not an extension of
U_j. H_A contains no nonzero one-side source image, but can contain a
mixed rank-one plane. Neither higher-rank PSD feasibility nor any
auxiliary entire solution is presented as a physical counterpair.

No new donor, geometry, radius, root, physical counterexample, extra
incidence, private memory of another worker, new actor or computation
was used. No shared control file, Goal or fact graph was changed.
The installed CLI did not expose a --version flag (that invocation
returned usage/exit 2), so no software version number is invented.
The actual backend evidence is the native Pharos fact/GM tool calls.
