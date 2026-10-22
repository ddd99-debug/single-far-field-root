# Exact inputs and used scopes

The submitted whole proposition has exactly two mathematical predecessors:

| fact_id | Exact scope used |
|---|---|
| e134fee5ad2d6fa8 | Equality on the unbounded common exterior, matching actual one-sided jets on the exposed orthogonal loop, and the first real transport equation in its stated normal coordinates. Its own physical-phase proof was read as a cross-check. No higher obstruction is attributed to it. |
| 2c98210dc59fde04 | Part 1 gives finite full boundary order for every nonzero real projection of the complete coefficient-one original field. Part 4 gives the exposed-curve jet entrance and actual real two-dimensional physical filtration; part 5 fixes the exact accepted orthogonal source signs. No source-budget or general exclusion is taken from this fact. |

Both were freshly acquired by native fact_get(with_proof=true) in this
session. Their actual result objects are saved as
NATIVE_e134fee5ad2d6fa8.json and NATIVE_2c98210dc59fde04.json.
They match the corresponding result objects in baseline/native/MAIN_*.json
exactly, including whole statement, proof, fact identity and predecessor list.
The historical AUTHOR wording inside an accepted proof is preserved and is
not used to contradict its native fact-graph identity.

The direct predecessor lists of those native objects are, respectively,
[] and [edce6d1507222d53,e134fee5ad2d6fa8]. This new proof does not separately
import a theorem from edce6d1507222d53; it cites the accepted scopes of 2c98.
No external published theorem is used as a new black box, so the new
external_refs list is empty.

## Fixed unverified author source

Repository: ddd99-debug/single-far-field-root.
Commit: a04bac7f1089b04db26615b25d0355a0743fa2b5.
Base archive path:
research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T050959Z/stage/.

| Source relative to that base | Git blob, locally verified with git hash-object --no-filters | SHA-256 of supplied Stage09 bytes |
|---|---|---|
| results/B2/continuation02/PROOF.md | a6a2a63617c82a462483bc068c7106dfd3e2db0b | d32f741e578d38d744b525cadaf4e89728cc1e9b2f6d794b75ad9cdf2ebcdccc |
| results/B2/continuation02/SOURCE_LEDGER.md | ce30961b7e40a4f1af1cf7516b8c0d9e9efd796e | 2a86d8d7c22270c9c782d05bf47138e1dfa14ea967222d36086e94580643da49 |

The entire supplied author proof §§1–8 and source ledger were read. They
remain author-unverified inputs, not mathematical predecessors. Their full
algebra has been reconstructed internally in the present whole proof.
No old correction packet or old symbolic script was imported. No novelty
is claimed for formulas already present in the fixed author body.

The exact task identity is 3b9c5841201129cb223c77eb413bb90fcdf17126.
The supplied task_packet checksums for TASK, CANDIDATE, and SOURCES all pass.
The current target has not changed.

## Current author computation

The newly written project script is
computation/stage09_B2/author/check_rational.py.
It ran once through pharos compute in the default tier; no bare Python,
heavy mode, numerical search or physical construction was used.
The complete script and its exact output are copied into this author
directory as check_rational.py and rational_output.txt.

The input is an indeterminate n and independent real wall and frame jets
through order two, with tau nonzero and all displayed coefficients
retained. It checks the four coefficients of
N[F_n-(d_1-d_2)] and the two weighted derivative identities by exact
symbolic cancellation. It does not interpolate from a finite list of n.
It is supporting computational evidence; the written proof supplies the
full finite formulas and coefficient identities for verification without
rerunning it. No finite-degree test is represented as an all-n proof.

Script SHA-256:
4e3820fcab7f7aac6f976ed929e9721ecc7b423de0d89710eac05cb83985643d.
Output SHA-256:
8ebe3805643e547cf037e99ab33ea585a0a0cca58fe8a969aaa83d90492c8300.

## Independence and limitations

No independent/ file or result has been read or written by the author.
No answer has been communicated to the independent actor. The filesystem
does not provide OS isolation; this is a read-history statement, not a
claim of technical access prevention. Independent comparison and release
belong to main. At initial readiness zero fact_submit calls had been made.

Terminal update: after main's exact release the author made one unchanged
whole submission. It was accepted as 5c672a0e2a039ba2 with precisely the
two predecessors listed here. There was no retry. See TERMINAL_BINDING.json
and ROUND_REPORT.md for the complete accepted source/log binding.
