# N18 flat-gap kernel — KERNEL_ONLY

The original fixed-plane-wave sound-soft uniqueness-or-exact-physical-counterexample Goal is ACTIVE and UNRESOLVED. This task concerns the asymptotic producer inside `lem:factor-at-a-positive-gap-disk`, not all N18 or the scattering problem.

## Contract fixed before implementation

The primary signature is:

```lean
theorem trace_eq_zero_of_positive_tangent_disk
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (n : ℕ) (a A : E × ℝ → ℝ) (w : E → ℝ)
    (hAcont : Continuous A)
    (hAhom : ∀ (s : ℝ) (v : E × ℝ), A (s • v) = s ^ n * A v)
    (ha : (fun v => a v - A v) =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)]
      (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖))
    (x : E) (r : ℝ) (hr : 0 < r) (hxr : ‖x‖ = r)
    (hgap : ∀ᶠ y in 𝓝 (0 : E), y ∈ Metric.ball x r →
      0 < w y ∧ a (y, w y) = 0)
    (ξ : E) (hξ : 0 < inner ℝ x ξ) : A (ξ, 0) = 0
```

Mathematical adaptation: the producer needs only continuity and real degree-n homogeneity, so the signature proves a stronger statement than the polynomial specialization. The base can be any real inner-product space; finite dimension is unnecessary for this producer. The standard product norm is equivalent to the Euclidean norm in finite dimensions, so its little-o statement has the intended meaning. `hw` at the unpunctured neighborhood includes `w 0 = 0` and is equivalent to that value plus derivative zero; the Taylor assumption uses the punctured closed upper half-space and imposes no extra origin value. No scaled limit or trace vanishing is assumed. Natural degree includes zero. No lower bound or finite order of the gap is assumed.

## Source binding checked before proof work

Read all staged mathematical and verifier files, including the full C4/finite-boundary-order dependency in `blueprint_verified.md`. Every byte count and SHA-256 in HANDOFF.json matched. Execution hashes also matched. Request has exactly `statement` and `proof`; these equal all bytes of `statement.md` and `blueprint_verified.md`. The 28,854-byte actual input equals exactly:

```text
Run_id: {HANDOFF.native_verifier_run}. Statement: {request.statement}. Proof:\n{request.proof}\n\nUse AGENTS.md to verify the above proof for the statement.
```

Here `\n` denotes a newline. Parsed raw text response = raw structuredContent = structured response. Its statement equals the request statement; projection onto verification_report/verdict/repair_hints equals canonical verification.json. Run `20260908T093904Z_e79de5201280` returned `correct`, critical_errors `[]`, gaps `[]`. This is scoped author-side verification, not terminal certification or Lean evidence.

| File | SHA-256 |
|---|---|
| original_terminal.md | a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3 |
| statement.md | e79de5201280b14cff0a5e11ae9c7b3e6a78411ef0f83ab0868e220e6a551b9b |
| blueprint_verified.md | bbc124212ae5b87eaab3daee93715e6a3fd3799135136d6e98b83fea8cd7fe45 |
| request.json | 6c396718b9a4b14c411bb577fbc7a129e7ea692658328099f91028b5201878d8 |
| verifier_response.raw.json | 973c9657c845e12c7e2974357340d694bf756535c2a64e1c400291dc06242991 |
| verifier_response.structured.json | bee08b63e4106c475b1b6b7bf6b25d130290e1a848bb56312b11aeddaedb18cf |
| verification.json | 7b6b011b34bc80204c0118244903009876eed6700b7e4e07ab9ea0e82db94dd0 |
| actual_verifier_input.txt | 912a96222e6f000c234ec85e73d550d663673562e439b41029a1863dff06ce3f |
| execution.json | 90bcdc5b9c8efbd99f3389e7885f7c2598f630da36ce759d30fe1520ec27b912 |
| HANDOFF.json | 53014fd9c8f1159aa75ee25204165fbbba89b356ec3a4354f221bdbaa191ef34 |
| TASK_SCOPE.md | 22d8de5a382e86d130f08c2eb442275ffb839637892ffe0627dcdf208c4e805d |

## External boundary

The PDE-to-finite-boundary-order result (including real-component nontriviality and the full C4 strong-continuation/reflection proof), construction and smoothness of the normal factor a, extraction of its Taylor expansion, harmonicity and nonzeroness of the physical leading polynomial, its relation under the generally nonorthogonal graph-flattening derivative, tangent endpoint visibility, and all global geometry remain source-verified external interfaces. No obstacle-class restriction is introduced. Polynomial square-factor/harmonic contradiction is an optional further algebraic bridge, not assumed by the producer.

## Native discipline

One lead, gpt-6-astra/max, one round, max_retries=0. Exactly two fresh native reviewers were used: mathematical-correctness-reviewer and verification-integrity-reviewer, both gpt-6-astra/max, neither spawning children. The honesty audit is folded into these two by the task-specific limit; a separate honesty-reviewer is skipped because a third reviewer is prohibited. No other helpers/runs, API calls, installations, toolchain changes or publication. The pre-edit LSP query reported that the new target did not yet exist; all subsequent proof edits were followed by LSP diagnostics.

The CLI reports run 0006 and this run 0007 with the same PID 2; run 0006 has no target files or task commits and is preserved. No historical controller narrative is used as route authority. Only the four authorized mathematical files and scoped native state are changed.

## Initial verified unit

The six exported analytic declarations pass LSP with no errors or warnings. `"$HORIZON_BIN" check RHNative.N18FlatGap --json` ran `lake build RHNative.N18FlatGap`, passed (returncode 0, no timeout, not reused), 3014 jobs, module 4.0 s, total 9.022 s, finished 2026-09-08T10:34:54.810386Z. Commit ccbb95f contains that source. The later whole-trace and multilinear-polynomial extensions are recorded below; no harmonic square-factor formalization is claimed.


## Optional extension signatures fixed before implementation

`trace_eq_zero` retains every parameter and hypothesis of
`trace_eq_zero_of_positive_tangent_disk`, with `(ξ : E)` arbitrary and no `hξ`.
Its conclusion is `A (ξ, 0) = 0`; the proof will consume the proved inward-direction
producer, homogeneity under negation, and continuity across the boundary hyperplane.

```lean
theorem multilinear_trace_eq_zero
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (n : ℕ) (a : E × ℝ → ℝ)
    (P : ContinuousMultilinearMap ℝ (fun _ : Fin n => E × ℝ) ℝ)
    (w : E → ℝ)
    (ha : (fun v => a v - P (fun _ => v))
      =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)] (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖))
    (x : E) (r : ℝ) (hr : 0 < r) (hxr : ‖x‖ = r)
    (hgap : ∀ᶠ y in 𝓝 (0 : E), y ∈ Metric.ball x r →
      0 < w y ∧ a (y, w y) = 0)
    (ξ : E) : P (fun _ => (ξ, 0)) = 0
```

This is the standard continuous multilinear diagonal representation of a
homogeneous polynomial. Its continuity and homogeneity will be derived from the
bundled map, including the empty-index constant case n=0.


## Verified kernel scope

All eight exported declarations are implemented without placeholders, and the
primary preimplementation signature is unchanged. The optional whole trace and
continuous multilinear specialization are also complete.
`"$HORIZON_BIN" check RHNative.N18FlatGap --json` passed on the expanded source:
`lake build RHNative.N18FlatGap`, returncode 0, not reused, no timeout, 3014 jobs,
module 2.7 s, total 3.903 s, finished 2026-09-08T10:37:42.265519Z (commit 2b9e2da).
An initial axiom-file check failed solely because `pp.width` is not an installed
Lean option; it was removed. The source proofs were unaffected. The repaired
axiom file passes LSP without errors or warnings; its serialized check is recorded
below. All eight printed axiom sets are exactly `propext`, `Classical.choice`,
`Quot.sound`. No custom axiom or `sorryAx` supports these theorems.

The whole-trace optional extension is included. Polynomial divisibility by the
normal coordinate, transport of its square factor through an invertible linear
map, and the harmonic-polynomial coefficient-recursion contradiction remain
unformalized, with complete mathematical proofs and `\notready` nodes. These
and the enumerated external PDE/global interfaces are not required kernel outputs.
Both independent mathematical/source and verification/honesty reviews returned
satisfactory with no blocking or major findings. There is no all-N18 or
original-Goal completion claim.

## All exported theorem signatures

These signatures are copied from the checked source with its section variables
made explicit on every theorem. `N18FlatGapAxioms.lean` independently prints all
actual imported signatures with `#check @...` and their transitive axioms.

```lean
open Filter Set Asymptotics
open scoped Topology
namespace RHNative.N18FlatGap
theorem eventually_smul_mem_tangent_ball
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (x ξ : E) (r : ℝ)
    (hr : 0 < r) (hxr : ‖x‖ = r) (hξ : 0 < inner ℝ x ξ) :
    ∀ᶠ s : ℝ in 𝓝[>] 0, s • ξ ∈ Metric.ball x r

theorem tendsto_gap_div
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (w : E → ℝ)
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖)) (ξ : E) (hξ : ξ ≠ 0) :
    Tendsto (fun s : ℝ => w (s • ξ) / s) (𝓝[>] 0) (𝓝 0)

theorem tendsto_rescaled_graph
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (w : E → ℝ)
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖)) (ξ : E) (hξ : ξ ≠ 0) :
    Tendsto (fun s : ℝ => (ξ, w (s • ξ) / s)) (𝓝[>] 0) (𝓝 (ξ, 0))

theorem tendsto_graph
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (w : E → ℝ)
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖)) (ξ : E) (hξ : ξ ≠ 0) :
    Tendsto (fun s : ℝ => (s • ξ, w (s • ξ))) (𝓝[>] 0) (𝓝 (0 : E × ℝ))

theorem tendsto_normalized_remainder
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (n : ℕ) (a A : E × ℝ → ℝ)
    (w : E → ℝ)
    (ha : (fun v => a v - A v) =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)]
      (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖)) (ξ : E) (hξ : ξ ≠ 0)
    (hupper : ∀ᶠ s : ℝ in 𝓝[>] 0, 0 ≤ w (s • ξ)) :
    Tendsto (fun s : ℝ => (a (s • ξ, w (s • ξ)) - A (s • ξ, w (s • ξ))) / s ^ n)
      (𝓝[>] 0) (𝓝 0)

theorem trace_eq_zero_of_positive_tangent_disk
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (n : ℕ) (a A : E × ℝ → ℝ) (w : E → ℝ)
    (hAcont : Continuous A)
    (hAhom : ∀ (s : ℝ) (v : E × ℝ), A (s • v) = s ^ n * A v)
    (ha : (fun v => a v - A v) =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)]
      (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖))
    (x : E) (r : ℝ) (hr : 0 < r) (hxr : ‖x‖ = r)
    (hgap : ∀ᶠ y in 𝓝 (0 : E), y ∈ Metric.ball x r →
      0 < w y ∧ a (y, w y) = 0)
    (ξ : E) (hξ : 0 < inner ℝ x ξ) : A (ξ, 0) = 0

theorem trace_eq_zero
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (n : ℕ) (a A : E × ℝ → ℝ) (w : E → ℝ)
    (hAcont : Continuous A)
    (hAhom : ∀ (s : ℝ) (v : E × ℝ), A (s • v) = s ^ n * A v)
    (ha : (fun v => a v - A v) =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)]
      (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖))
    (x : E) (r : ℝ) (hr : 0 < r) (hxr : ‖x‖ = r)
    (hgap : ∀ᶠ y in 𝓝 (0 : E), y ∈ Metric.ball x r →
      0 < w y ∧ a (y, w y) = 0)
    (ξ : E) : A (ξ, 0) = 0

theorem multilinear_trace_eq_zero
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (n : ℕ) (a : E × ℝ → ℝ)
    (P : ContinuousMultilinearMap ℝ (fun _ : Fin n => E × ℝ) ℝ)
    (w : E → ℝ)
    (ha : (fun v => a v - P (fun _ => v))
      =o[𝓝[{v : E × ℝ | 0 ≤ v.2} \ {0}] (0 : E × ℝ)] (fun v => ‖v‖ ^ n))
    (hw : w =o[𝓝 (0 : E)] (fun y => ‖y‖))
    (x : E) (r : ℝ) (hr : 0 < r) (hxr : ‖x‖ = r)
    (hgap : ∀ᶠ y in 𝓝 (0 : E), y ∈ Metric.ball x r →
      0 < w y ∧ a (y, w y) = 0)
    (ξ : E) : P (fun _ => (ξ, 0)) = 0

end RHNative.N18FlatGap
```

## Serialized axiom evidence

`"$HORIZON_BIN" check --lean N18FlatGapAxioms.lean --json` ran
`lake env lean /home/mathlab/rh-native-b/horizon/lean/N18FlatGapAxioms.lean`:
passed, returncode 0, not reused, no timeout. Finished
2026-09-08T10:38:38.088088Z. All eight signatures printed and all eight transitive
axiom sets were `[propext, Classical.choice, Quot.sound]`. Full actual output is
in this session's `n18-axiom-check.log`; Horizon also records the command result.
The preceding failure on the unsupported print option is retained in the native
check history and superseded by this repaired check.

Content hashes at the independently reviewed revision 0fde954 (the final
blueprint adds only checked-status markers):

- RHNative/N18FlatGap.lean: `9d403b8ce3a99ead1218ec27ce14f2da8fbf754fd4cf6750d4fc43dba341a008`
- N18FlatGapAxioms.lean: `adcbd1c0ff3254e2ff52c0cc3da218c605fdd8e37086a50ed47d1a962a9bc007`
- blueprint/src/n18_flat_gap.tex: `65b596ae10588e63d68280d3ac7d988d45939e7df2ca4aae87ab8786fd847d8a`

## Native graph preservation

The first explicit, narrow graph sync added 9 N18 blueprint nodes, 9 Lean nodes
(including one private identity), and 16 edges, but the installed sync also marked
248,617 pre-existing nodes stale because it treats a selected source set as the
whole graph. The full-source reconciliation completed successfully: 11 blueprint nodes,
248,624 Lean declarations, and 18 generated edges, with no new stale nodes. It
restores the old source population and old generated edges alongside N18. The
mathematical sources are unchanged.

The native graph now has a source configuration in `lean/hgraph/config.yaml`
pointing to `.archon-horizon/blueprints/lean-entry.tex`, which contains only input
paths to the preserved old `content.tex` and the new `n18_flat_gap.tex`. All old
Lean sources, including library sources, remain in the sync population. This
is authorized local graph state; no lake file, toolchain or old mathematical
source was changed. A session-local copy of the same graph input list records
the restoration command. These generated input lists contain no new mathematical
statements or proof assumptions.

The temporary-directory dry run found no cleanup candidates. No cleanup was
performed. No janitor helper was spawned because the task prohibits additional
helpers; the lead handled the graph issue directly.


The full-source graph scan reports existing library-wide scanner warnings:
2,816 duplicate declaration names and 246,139 declarations unattached to any
blueprint node. The pre-task graph cache already reports duplicate library/test
names and scans the entire dependency tree. No N18 export is duplicated or
unattached. These library-scanner warnings are retained rather than altering
old dependencies or performing unrelated cleanup; no third reviewer/janitor is
authorized. There were no missing N18 Lean attachments or dependency labels.

Post-repair verification: a complete scan of all graph-node metadata found
**zero stale nodes**, with both original blueprint nodes preserved. The two
original generated edges and the 16 new N18 edges are present. The full-source
warnings do not include missing N18 attachments or labels.


## Independent reviews and final coverage

- **mathematical-correctness-reviewer**, fresh gpt-6-astra/max: satisfactory,
  high confidence. Read the entire staged proof including C4 and actual code.
  Confirmed tangent-ball entry, right-sided nontriviality, normalized remainder,
  substantive consumers, n=0 and arbitrary flatness. Its Lean edge probes checked
  `hw` implies `w 0 = 0`, degree-zero constancy and empty-index multilinear maps.
  No mathematical, source-fidelity or honesty defect was found.
- **verification-integrity-reviewer**, fresh gpt-6-astra/max: satisfactory,
  high confidence. Independently reproduced all staged hashes/full input/result
  identities. Rechecked the named module, freshly elaborated the actual source,
  and checked the importing audit. All returned 0 with no errors/warnings,
  timeout or reused result. All eight signatures and axiom sets match the
  documented contract. No blocking or major findings.

Independent exact commands, from `lean/`, through the installed Horizon CLI:

```text
"$HORIZON_BIN" check RHNative.N18FlatGap --json
  passed; 3014 jobs; 1.259 s
"$HORIZON_BIN" check --lean RHNative/N18FlatGap.lean --json
  passed; fresh source elaboration; 3.584 s
"$HORIZON_BIN" check --lean N18FlatGapAxioms.lean --json
  passed; final complete signature/axiom capture; 2.350 s
```

The reviewer preserved `n18-verification-review-source.log` and
`n18-verification-review-axioms.log` in this session. The installed Lean version
is 4.33.1 (819816b2e0a3bf405af45ae5c7af2491d8f5bee6); actual mathlib HEAD is
0df444a360eaa60ab8c11dca51a86af692955474. The generated module olean hash is
`6dce0d678525cfe380f036fdaf712ae60e9c55a8013c38648e3c643ffd5ba8e5`.
`RHNative.lean` and lake files remain unchanged. A default-root build was not
run and is not claimed to cover this module.

**Claim class:** proved producer from explicit analytic inputs. The first unmet
kernel producer before this task was the flat-gap scaled Taylor argument; it is
now proved, and substantively consumed by whole-trace vanishing and the
continuous multilinear polynomial specialization. The next optional unformalized
bridge is normal-coordinate polynomial divisibility/square-factor transport and
the harmonic square-factor contradiction. All enumerated PDE/global interfaces
remain external. The original scattering Goal is ACTIVE and UNRESOLVED.

**Honesty-reviewer:** separate invocation skipped because the specific task
permits only the two named reviewers; its asymptotic, assumption, vacuity,
consumer and coverage audit was folded into both completed reviews. Neither
reviewer spawned a helper. No substantive finding required a proof change.

Six blueprint nodes receive `\leanok`, covering exactly the eight exported
proved declarations and their local dependency cone. The two algebraic
obligations retain `\notready`; the external-interface remark has no Lean
attachment. The blueprint's mathematical text is unchanged after review.

Final blueprint SHA-256: `2ff2bb899f58c2d0074483d0eac22857cecd4d1f244333e7edfc3637bb71fe0a`. The Lean proof hash remains unchanged. The final audit-file whitespace correction is recorded below.


## Final native state

The configured `"$HORIZON_BIN" graph -p lean sync` completed successfully with
11 blueprint nodes, 248,624 Lean declarations and 18 edges. The six N18 kernel
nodes are `lean_ok`; the harmonic-factor lemma and polynomial-contradiction
corollary remain `empty`/`\notready`, and the external-interface remark is
unattached. Both original blueprint nodes retain their previous proved states.
The main producer has a graph comment and a review attachment recording the two
independent verdicts. Memory I-0002 retains the graph source-population warning;
there are no unread conversations or standing protections.

The final diff check found one extra blank line at the end of the axiom-print
file. Removing it changed no Lean tokens. LSP remained clear, and the importing
axiom check was rerun on that exact final file. The new audit-file SHA-256 is
`ad465adf56fa9d1b5e7c253961ef547f2be9a3fb5e08d020f1d414ff69868c70`.

That final `"$HORIZON_BIN" check --lean N18FlatGapAxioms.lean --json` passed:
returncode 0, not reused, no timeout, 2.195 s, finished
2026-09-08T10:50:19.226982Z. All eight transitive axiom sets remain exactly the
three standard axioms. Full output: session `n18-axiom-final.log`. Final
whitespace validation passes. All staged reference hashes and the baseline
RHNative root, lake files, toolchain and old blueprint entry remain unchanged.

**Stopping boundary:** the authorized KERNEL_ONLY objective is complete,
including the optional whole-trace and multilinear-polynomial extension. The
optional harmonic square-factor bridge was not formalized in this bounded
round. No automatic retry or further run is launched. The task may be native
`done`; this does not complete any PDE/global interface, all N18, or the original
scattering Goal.
