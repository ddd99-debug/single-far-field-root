# Prepublication scope audit — continuation 004

Status: **PREPUBLICATION_PENDING**. Original mathematical Goal: **UNRESOLVED**.
This checks planned publication wording, not mathematical Goal completion.
The audit did not execute the finalizer, call a native verifier, publish,
alter any frozen mathematical source, or activate B.

The controller's assignment described three pending native responses.
The read-only snapshot obtained during this audit instead contains ten
completed entries: M21 has since returned `correct / 0 / 0`; the saved
M22 and M23 transports remain `RUNNING`. Thus neither the planned twelve
accepted inputs nor completed publication is a present finding of this
audit. The snapshot and input hashes are in `AUDIT_MANIFEST.json`.

## Inputs and method

Read the complete proposed `.runtime/finalize_c004_v2.py`, the nine-entry
`scope` dictionary it reads from `.runtime/finalize_c004.py`, and the
complete `resonant_shape_attack/UNIFORM_TWO_PARAMETER_CANDIDATE.md`.
Inspected the current completed-run list and M21/M22/M23 saved transport
states. The finalizer was read as source text, never imported or executed.

The v2 finalizer is mutable controller material. This review applies to its
SHA-256 `e96b45ec0bdff67090ab838a9df10d38273f9afa965ecd271ba5faa1341b9c16`.
The uniform two-parameter mathematical input has SHA-256
`8879098733274f162d5dedf62ecd5cec7e09330175e6ab13f900c738f37c8f9c`.
Any subsequent controller changes need a final diff check by the parent.

## Concrete publication edits

1. **Issue report, source line 203: correct the claimed write location.**
   The planned sentence says that new materials occur only within
   `continuation_004/`, while the same script updates relay-level rolling
   entry files, including `RESULT.md`, `RESUME.md`, `VERIFICATION_INDEX.md`
   and `PR_BODY.md`. Those updates are inside the user-authorized relay
   root, so this is a reporting correction, not an authorization objection.
   Suggested replacement:

   > 新增研究材料集中在 `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_004/`；另更新有原样备份的 relay 滚动入口，全部写入仍限用户指定 relay 目录。

2. **PR body, source line 209: spell out the exact excluded class and
   the physical-thickening quantifier.** Its compressed phrase
   “统一双参数邻域的同心环带闭零域排除” can be read as excluding arbitrary
   zero domains in an annulus. The full theorem instead requires
   `B_(r_*-h) subset Omega` and `closure(Omega) subset B_(r_*+h)`.
   The primary uniform conclusion concerns the precise two-window screen;
   smooth physical thickening is chosen separately for each fixed
   `(R,epsilon)`. Add, for example:

   > 统一结论首先针对精确两窗口屏，仅排除包住内球、闭包位于外球内的同心夹持零域。每个固定半径/孔径再选足够薄的光滑物理厚化，不声称统一厚度率；屏本身不是原题的 admissible 障碍。

   In the Issue report's source line 194, similarly replace “包住内球、
   处于固定薄环带的完整零域” by “包含内球、闭包位于外球内，且整个边界为零的开域”.
   The domain itself contains the inner ball; it is its boundary that is
   confined to the radial shell. This precision does not change the proof.

## Scope distinctions already stated correctly

- Planned RESULT, RESUME, Issue report and PR body all explicitly leave
  the original fixed-`k,d`, coefficient-one, full three-dimensional smooth
  sound-soft obstacle problem unresolved. They assert neither a complete
  uniqueness proof nor an exact distinct admissible equal-data pair.
- The uniform two-parameter proof states the nonparallel window geometry,
  non-cophased physical closed-sphere loads, fixed two-window family,
  concentric sandwich, and the ordering
  `exists h,rho,epsilon0; for all (R,epsilon); exists direction`.
  No detuning/aperture relative rate or amplitude bound is imposed there.
  The physical thickness remains chosen last for each fixed parameter pair.
- M20's bounded dark regime is separated from M21's unbounded regime;
  M22 includes coincident bright shifts and phase alignment. The proposed
  new uniform result therefore does not keep an obsolete dark/bright
  gap as the next open task. This is a description of the proposed proof
  scopes; its actual native acceptance remains pending here.
- The finite-point-jet phase theorem's polar matched-dipole exceptions are
  retained. The unbounded-dark summary describes an atom/dipole split
  and support away from the limiting phase zeros, rather than claiming
  every finite jet is excluded. “Poles” here belong to the limiting
  degree-one mode and are not silently identified with the incident axis.
- Four-point planar zeros and the free-coefficient polygon constructions
  remain auxiliary models. They are not presented as physical equal-data
  obstacle counterexamples. General polygon order still has an explicit
  alias-nonvanishing condition; the actual full-tail certificates are
  restricted to the listed triangle and `N=4,5,6` cases.
- Exposed-contact and nested-pair reductions preserve the possible
  enclosure of old obstacle material. They do not apply a theorem about
  a whole zero domain lying in the physical exterior to a component
  whose interior contains old material. Arbitrary moving-wall and
  general off-axis configurations are not declared resolved.
- A native `NOT_RUN` auxiliary packet is excluded from accepted inputs.
  Historical wrong results are said to be preserved. Pre-submission v2
  notation repairs are distinguished from actual native rejections.
- Native author-side checks, this local author-side scope review, project
  final nonauthor certification, and Lean formalization are distinguished.
  No theorem compilation or axiom audit is claimed.

## Finalization obligations, not yet checked off

The twelve planned candidate names are seven M14–M20 entries, M21–M23,
and the two N entries. The v2 source guards exact name-set equality,
length twelve, all verdicts `correct`, and zero errors/gaps before writing
accepted-result text. With the observed ten-entry list this guard would
fail; no attempt was made to execute it. After any actual rejected result,
the parent must preserve that response and adjust new-rejection counts
and replacement naming before publication, rather than use a success-only
list to imply zero rejected submissions.

The script's check of `glob('*/TRANSPORT.json')` checks only files that
exist; by itself it does not prove transport completeness for the candidate
set. Its `running_research_processes_at_recording: []` is a written literal,
not a process observation. Before publication the parent must confirm
every expected actual response, exact request/proof/report/hash binding,
each transport terminal state, and the real process state. This audit
does not substitute a local inspection for either pending native response.

The proposed Issue text also intentionally contains a current-commit/CI
placeholder. Replace it with the actual published HEAD and actual check
outcome; verify PR #91 remains draft/open and report the real receipt.
Likewise validate the preserved-file count, rolling-entry backups and
private-log exclusions against the final file tree. These are required
post-run publication facts, not conclusions certified by reading a
prepublication generator.

## Reviewer boundary

This reviewer previously authored parts of the c003 physical-vortex and
two-kernel work and c004 multi-window/polygon tests, and separately audited
the M21 draft. This is an author-side publication-scope review with that
history disclosed, not an independent nonauthor certification of those
mathematical inputs. No newly asserted original-goal completion was found.
The edits above and final actual-state checks remain open at this snapshot.
