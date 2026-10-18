$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outDir = Join-Path $taskRoot 'results/c145'
$utf8 = [System.Text.UTF8Encoding]::new($false)
function Write-Live([string]$name, [string]$content) {
 [System.IO.File]::WriteAllText((Join-Path $outDir $name), $content.Trim()+"`n", $utf8)
}
$frozenBefore = @{}
foreach ($dir in @('review_001','review_002','review_003')) {
 foreach ($file in Get-ChildItem -LiteralPath (Join-Path $outDir $dir) -Recurse -File) {
  $frozenBefore[$file.FullName] = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash
 }
}

Write-Live 'RESULT.md' @'
# C145 author checkpoint

CHECKPOINT

T_QN is not proved. No new class of original obstacle pairs is excluded.
This is an accurate early author closeout at the current mechanism boundary,
as permitted by the task and coordinator. It is not a claim that time or
quota is exhausted, that T_QN is false, or that the outer coordinator has
made a final adjudication. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

**Correctness and evidence.** Actual native correct returns are recorded
separately for frozen review001 at02:35:58.565112Z, review002
at03:40:07.149489Z, and review003 at03:55:20.349456Z.001 covers its exact
A/B/C source-envelope, period and conditional-return scope.002 covers
its exact A-D support-Q approach, both endpoint germs, local same-label
crossing and precisely seeded compact-leaf continuation.003 covers its
exact014/015/016 A-C contact compensation and complete OFF-Q physical
return. No later author calculation, novelty claim or target exclusion
inherits these verdicts. No verification is in flight at this checkpoint.

**Actual state increment.** The endpoint and local source crossing are
paid within002's scope.003 pays the nonzero contact correction, including
the top/side faces, original plane charge, all modes and full K-wall
comparison, and pays the complete off-Q return with every overlap glued.
The first gap is consequently nonlocal same-Q transport, not the local
endpoint or physical return.

The later017-021 work remains AUTHOR_RESEARCH.017 selects a definite
algebraic Q path with a compact middle source region and a non-null far
end.018 proves a conditional far consumer for a complete eventually
fixed compact source system, whose availability is not proved.020 pays
the joint regularization of the principal reference at critical source
configurations, retaining the endpoint terms and the nonzero REAL SOURCE
cut operator. The same-shell identity still leaves a common holomorphic
correction undetermined.020 is frozen as preparation, without new review.

021 and SCOPE_NOTE_021 distinguish a legal ball geometry from an available
same-data configuration. The unconditional result is geometric root-family
isolation. All common-field/Q-zero transport in its sections4-5 is
conditional on the hypothetical pair. The selected root circle cannot
supply zero labels at the other two roots; this does not show their field
values are nonzero. It is not a new ball exclusion or a realized zero
family. The coordinator's C139 B_all scope report is recorded without
reopening or importing its proof.

**Novelty.** The meaningful project increments are the explicit support
endpoint crossing and its complete post-crossing compensation/physical
return. The standard Wronskian, old large loop, automatic same-shell
identity, and conditional far asymptotics are not claimed as new physical
exclusions or globally novel theorems. Later corrections delimit the
mechanism; correct-count is not a measure of target progress.

**First open arrow.** Construct the normalized FULL ambient two-phase
Q continuation through017's compact middle source region to its far end,
with the complete transported sources and common far correction determined.
The cut current fixes a reference defect, not this actual field transport.
Neither R=0, bounded-entire/J membership, nor an eventually fixed compact
representation has been proved. The tested mechanisms presently provide
no justified executable next step for this arrow; this is not a proof
that the arrow is impossible.

All original phases, the unit plane, full angular modes, hidden fluid,
resonance kernels, seams and source labels are retained. No fourth review,
helper, author verifier, Goal change, service restart or automatic next
activation is requested. Latest coordinator quota report:13%, with5%
reserve; no fresh quota reading or exhaustion is claimed. Original
T0=2026-10-17T01:33:38Z and hard stop11:33:38Z remain unchanged.
The outer coordinator owns GitHub archiving; this author checkpoint
claims local persistence and checksums only.
'@

Write-Live 'STATEMENT.md' @'
# C145 statement and exact scope

CHECKPOINT. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

The fixed target is T_QN: P(y)=sum_i(y_i^4+y_i^2)-1, K={P<0}; for
every fixed kappa>0, every real unit delta and the original coefficient-one
plane exp(i kappa delta.y), every legal smooth CB D strictly compactly
contained in K has different complete complex far field from K. No
centering, convexity, star-shapedness, analyticity or simple-spectrum
condition is added to D. The complete original statement is reproduced
verbatim in the final target section of PROOF.md and blueprint.md.

Under a hypothetical same-data pair the common shell e, both material-to-
fluid normal densities q_D/q_K, and both original full phases are used.
The following are exact LIMITED reviewed statements, not T_QN:

- review001 A/B/C: actual source envelope and its closed-source period;
  complete physical return; conditional full same-label return classification.
- review002 A-D: actual009 support-Q path, both full endpoint germs,
  local same-label Q crossing, and conditional007 leaf propagation only
  after a full seed and only along compact paths in its stated leaf.
- review003 A-C: actual local loop versus incomplete root allocation;
  nonzero full contact compensation, all-mode and whole-wall comparison;
  complete new OFF-Q physical return and all-overlap gluing.

Their separate actual acceptance receipts are present. They neither
assert a nonphysical zero-wall return nor supply a far Q-zero arrival.

017-021 remain AUTHOR_RESEARCH.020's frozen statement is limited to the
specified joint regularized reference current, exact operator defects,
and automatic same-shell identity on its stated domains.021's ball is
only a legal geometry. Its root isolation is unconditional; its common-
field/Q-zero assertions are conditional on a hypothetical same-data pair,
as detailed in SCOPE_NOTE_021.md. Other-root field values are not proved
nonzero. No new physical exclusion is claimed.

First open arrow: normalized full ambient two-phase Q continuation
through017's compact middle source region to its far end, with its full
transported source system and common far correction determined.
No complete target proof or verified target blueprint is available.
'@

Write-Live 'RESUME.md' @'
# C145 author handoff at early checkpoint

CHECKPOINT. Activation C145_20261017T013338Z. RH_MODE=RETHLAS_ONLY;
HISTORY_VISIBILITY=V2_FULL_HISTORY. The author closes at a precisely saved
mechanism boundary; the original target remains unproved. No automatic
resume, C146, new Goal or quota-reset continuation is authorized here.

Original clock: T0=2026-10-17T01:33:38Z; remaining scheduled confluences
05:33:38/07:33:38Z, freeze priority09:33:38Z, closeout11:03:38Z, hard
end11:33:38Z. No clock reset. Latest coordinator quota report13%, reserve5%;
this is not a new live quota measurement or a consumption target.

## Actual review state

001 correct02:35:58.565112Z, run20261017T022822Z_dc498509ac9b: exact
A/B/C source-envelope/period, physical return and conditional complete
same-label return classification.005 and later are not covered by001.

002 correct03:40:07.149489Z, run20261017T033150Z_643aefde6f32:
exact A-D support-Q approach, both full endpoint germs, local same-label
Q crossing and precisely seeded compact-leaf continuation. Its013 amendment
retains two-layer integration by parts; zero-D reduction is not an exclusive
endpoint mechanism. Response SHA256:
e6c4746f1b9f71748f44a06ae7bba9705f79d568e86855fc14f2ad716c37fcc0.

003 correct03:55:20.349456Z, run20261017T034629Z_cc8557e8fef7:
exact014/015/016 A-C contact compensation and complete OFF-Q physical
return. Response SHA256:
4ab4dd6d21141f323a3d4d7f04783dd36978e34ac039b850e3c5a7a101a36ad5.
No critical errors/gaps were reported in these actual scoped returns.
The three separate ACCEPTANCE_REVIEW files and full frozen response
bindings are authoritative for this evidence. Frozen originals stay fixed.
Native verification inflight0; no fourth review requested.017+ are unreviewed.

## Mathematical state to preserve

001 distinguishes projected from root-weighted cycles, retaining seams
and multiplicities.002 compares the same e's walls with side/contact/plane
terms.003 constructs A=A0 union A1; its far-return classification remains
conditional.004 is a complete physical off-Q return.005 is a genuine old
large-loop nonphysical return U_loop=E-U with defect Cq and incoming
coefficient -sigma i kappa mu; it loses the zero wall. Its source-label
substitution has a separate -sigma Jq correction. Do not conflate these.

009 selects a global coordinate support A=(r,alpha,beta) and an explicit
physical Q path to a unique real-source contact.011-013 pay both full
endpoint germs and the local same-label Q crossing. The seeded007 leaf
tool propagates full germs along compact leaf paths, not Q-zero values
between distinct roots.014 retains the actual local moving-sphere loop;
partial original-source root allocation alone yields U+C_E q_D, requiring
the nonzero correction -C_E q_D. Its top/side shell representation and
original plane charge are explicit. The correction is non-entire and its
wrong-mode coefficients cancel the allocation in every mode.016 supplies
the cap complement and L1/H1 distribution facts.015 glues the imaginary
contraction of a smaller endpoint ball on every overlap, yielding a
complete physical OFF-Q return. This is not a nonlocal Q connection.

017 freezes t at the endpoint and takes Y(B)=(x(B),alpha+iBt2,beta+iBt3),
x^4+x^2=S(B). The algebraic path leaves the support tube and has a compact
middle source incidence region. At infinity x/B=c with c^4=-(t2^4+t3^4),
so the leading direction is non-null. Algebraic branch avoidance does
not pay actual field transport.018's exact two-root/two-layer far consumer
requires an ACTUAL eventually fixed compact complete source system;
the local reproducing sphere for the original plane prevents assuming it.

019's ordinary cut-current formula is rigorous only on its paid transverse
chart.020 separately supplies joint (B,v) mollification on compact regular
B charts with ImY bounded away from zero: tangential complex source rank
gives uniform integrability; its full weak limit retains the annular
endpoint term. It does not assign separate singular delta pullbacks at
critical points. The REAL SOURCE operator has a nonzero cut defect; the
same-shell identity includes it. At the far end the two reference layers
agree, leaving a COMMON holomorphic correction, not proving R=0 or J-class
membership.020 is frozen as AUTHOR preparation in FREEZE_PREPARATION_020.json.

021 tests r=1/2,a=49/100,epsilon=1/1000 and D=B_epsilon(A-epsilon e1).
This is legal geometry only, not an available same-data configuration.
For the whole real t circle the polynomial has exactly one simple root
in |zeta|<1/8 with Re zeta>43/3025. Its path returns to the same root.
The other two right-half-plane roots at t0 lie outside that disk. Thus
this selected rotation supplies no connection to their zero labels.
ALL field/Q-zero conclusions in sections4-5 are conditional on a hypothetical
same-data pair; no actual zero family or nonzero field values at the other
roots are asserted. SCOPE_NOTE_021 records the amendment. The coordinator's
C139 B_all scope report is noted only; its proof was not reopened/imported.
The BigInteger log checks rational bounds, not the analytic field proof.

## Exactly one first open arrow

Construct normalized FULL ambient two-phase Q continuation through017's
compact middle source region to its far end, with the complete transported
sources and common far correction determined. Currents of the principal
reference, local germ/return, and the isolated support-root family do not
supply this arrow. Neither original-pair exclusion nor T_QN follows.
The tested mechanisms presently have no further justified executable step;
new nonautomatic input is needed before extending the same calculation.
Do not restart cone-norm, old-loop, root-allocation or automatic current
calculations as substitute terminal work.

## Operational evidence

Upstream memory_init and first theorem-search calls returned "user rejected
MCP tool call"; TOOL_RECEIPTS_001.json retains them. No retry or bypass.
Local files are authorized persistence, not successful native memory calls.
The Python arithmetic attempt returned exit1 with empty output; its WindowsApps
alias receipt is operational only. The separately saved PowerShell BigInteger
script produced SUPPORT_FAMILY_021_EXACT_LOG.json with15 true arithmetic checks.
No float scattering, optimizer, parameter scan, model test, service change,
Horizon restart, helper, author verifier, canonical-control edit or Goal
change was performed. The outer coordinator alone handles independent review
and private GitHub archival. This closeout supplies local bytes and hashes.
'@

Write-Live 'DEPENDENCY_GRAPH.mmd' @'
graph TD
  TASK[Fixed T_QN and original unit plane] --> SHELL[Same e and q_D q_K both phases]
  FOUND[C048 and complete C143 physical source foundations] --> OLD[C144 exact frozen local scopes]
  OLD --> P1[001 projected and weighted cycles]
  SHELL --> P2[002 full side contact and plane splitting]
  P1 --> P2
  OLD --> A[003 actual A and period law]
  A --> RETURN[004 complete physical return]
  R1[Actual review001 correct exact A B C] --> A
  R1 --> RETURN
  LOOP[C143001 full old large loop] --> P5[005 different return loses zero wall]
  SHELL --> P5
  FOUND --> P9[009 actual support Q approach]
  P9 --> END[011 012 both full endpoint germs]
  AMEND[013 two-layer scope amendment] --> END
  R2[Actual review002 correct exact A-D] --> END
  END --> LEAF[007 seeded compact leaf extension only]
  END --> CONTACT[014 actual loop and nonzero contact correction]
  CAP[016 cap complement and L1 H1 proof] --> CONTACT
  SHELL --> CONTACT
  END --> NEWRETURN[015 all-overlap glue and full OFF-Q return]
  R3[Actual review003 correct exact A-C] --> CONTACT
  R3 --> NEWRETURN
  END --> CURVE[017 chosen nonlocal algebraic Q curve AUTHOR]
  CURVE --> FAR[018 conditional fixed-compact far consumer AUTHOR]
  CURVE --> CURRENT[019 transverse reference current AUTHOR]
  CURRENT --> JOINT[020 frozen joint reference current AUTHOR]
  SHELL --> JOINT
  END --> FAMILY[021 legal geometry and isolated root family AUTHOR]
  LEAF --> FAMILY
  SCOPE[021 field statements conditional on hypothetical pair] --> FAMILY
  CURVE --> OPEN[OPEN normalized full ambient middle Q bridge and far correction]
  JOINT --> OPEN
  FAMILY --> OPEN
  FAR -. hypotheses unpaid .-> OPEN
  NEWRETURN -. off Q only .-> OPEN
  OPEN -. not proved .-> TARGET[T_QN no new original-pair exclusion]
'@

$receipts = @()
foreach ($n in @('001','002','003')) {
 $r = Get-Content -LiteralPath (Join-Path $outDir ('ACCEPTANCE_REVIEW_'+$n+'.json')) -Raw | ConvertFrom-Json
 $receipts += @{review=$n;receipt='ACCEPTANCE_REVIEW_'+$n+'.json';actual=$true;verdict='correct';details=$r}
}
$state = @{
 activation='C145_20261017T013338Z'; T0_utc='2026-10-17T01:33:38Z'; hard_stop_utc='2026-10-17T11:33:38Z'
 RH_MODE='RETHLAS_ONLY'; history_visibility='V2_FULL_HISTORY'; verdict='CHECKPOINT'; research_status='EARLY_AUTHOR_CHECKPOINT'
 T_QN_closed=$false; new_original_pair_exclusion=$false; target_verified_blueprint=$false
 independent_reviews=$receipts; native_verification_inflight=0; review004_requested=$false
 author_only_later=@('017 definite algebraic Q curve, actual middle transport unpaid','018 conditional fixed compact far consumer','019 ordinary current limited to paid transverse chart','020 joint reference regularization and full real-source cut defect, frozen preparation','021 isolated geometric root family; all common-field conclusions conditional on hypothetical same-data pair')
 first_open_arrow='Construct normalized full ambient two-phase Q continuation through017 compact middle source region to its far end, with complete transported sources and common far correction determined.'
 no_executable_next_step_in_tested_mechanisms=$true; global_arrow_refuted=$false
 last_coordinator_quota_percent=13; reserve_percent=5; live_quota_checked_here=$false; quota_or_time_exhausted_claimed=$false
 new_model_roles_by_author=0; goal_changes=$false; service_changes=$false; canonical_control_changes=$false; automatic_resume=$false; next_activation=$false
 native_memory_status='Initial rejection retained; no retry or bypass; local persistence only'
 publication_controller='outer coordinator'; new_remote_archive_claimed=$false
 scope_note='SCOPE_NOTE_021.md'; C139_B_all_use='coordinator scope report only, proof not reopened or imported'
 saved_utc=[DateTime]::UtcNow.ToString('o')
}
Write-Live 'STATE_DELTA.json' ($state | ConvertTo-Json -Depth 16)

$failures = @{
 activation='C145_20261017T013338Z'; status='AUTHOR_RESEARCH'; verdict='CHECKPOINT'
 entries=@(
 @{route='019 later critical symbolic pullback';first_unpaid_line='Assign W(q)delta(Im q) and a chain rule at arbitrary critical configurations';correction='020 supplies a joint L1 limit and full weak derivative on its exact compact-chart domain, retaining the annular term';remaining='Actual normalized ambient field transport is not obtained'},
 @{route='Homogeneous real-source test on reset cut';first_false_line='The principal reset kernel solves the homogeneous real-source Helmholtz equation on its cut';evidence='020 J10 and J13 retain the nonzero real-source cut operator and the complete same-shell term';target_refuted=$false},
 @{route='Two-wall reference equality fixes the common correction';first_unpaid_line='R_D=R_K implies their common holomorphic correction is zero or belongs to a fixed compact J class';evidence='020 section5; identical reference differences leave the common homogeneous term undetermined'},
 @{route='Selected real support-direction circle reaches other zero roots';first_false_line='The021 isolated root path reaches either of the other right-half-plane roots at t0';evidence='Uniform one-root disk |zeta|<1/8; the other roots lie outside';scope='Legal geometry only. Common-field conclusions conditional. No other-root nonzero field value or new physical exclusion follows'}
 )
 first_open_arrow=$state.first_open_arrow
}
Write-Live 'FAILED_PATHS_005.json' ($failures | ConvertTo-Json -Depth 8)

$freezePath = Join-Path $outDir 'FREEZE_PREPARATION_020.json'
if (Test-Path -LiteralPath $freezePath) { throw 'Preparation020 already frozen; do not overwrite its manifest.' }
$freeze = @{
 activation='C145_20261017T013338Z'; frozen_utc=[DateTime]::UtcNow.ToString('o')
 file='DERIVATION_020_JOINT_MIDDLE_CURRENT_AND_REAL_SOURCE_DEFECT.md'
 sha256=(Get-FileHash -LiteralPath (Join-Path $outDir 'DERIVATION_020_JOINT_MIDDLE_CURRENT_AND_REAL_SOURCE_DEFECT.md') -Algorithm SHA256).Hash.ToLowerInvariant()
 status='AUTHOR_RESEARCH'; purpose='Frozen preparation and correction per coordinator instruction; not a new review packet'
 independently_reviewed=$false; review_requested=$false; T_QN_closed=$false
 scope='Specified joint reference regularization, retained endpoint terms, full-target and real-source defects, and automatic same-shell identity only'
 first_open_arrow=$state.first_open_arrow; repairs='Save separate version; do not overwrite frozen source bytes'
}
Write-Live 'FREEZE_PREPARATION_020.json' ($freeze | ConvertTo-Json -Depth 5)

foreach ($path in $frozenBefore.Keys) {
 if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $frozenBefore[$path]) { throw ('Frozen review changed: '+$path) }
}
$log = @{utc=[DateTime]::UtcNow.ToString('o');operation='Synchronize local live checkpoint and freeze020 preparation';frozen_review_files_checked=$frozenBefore.Count;all_frozen_review_hashes_unchanged=$true;terminal_verdict='CHECKPOINT';target_proved=$false;control_modified=$false;remote_archive_performed=$false}
Write-Live 'UPDATE_CHECKPOINT_005_LOG.json' ($log | ConvertTo-Json -Depth 4)
Write-Output ($log | ConvertTo-Json -Depth 4)
