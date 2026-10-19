$ErrorActionPreference = 'Stop'
$taskRoot = 'G:\CB2D-R001-20261016\research\CB2D_UNIQUENESS\rounds\R010\native\generation'
if ((Get-Location).Path.TrimEnd('\') -ne $taskRoot) { throw 'Unexpected cwd; no files written.' }
$out = Join-Path $taskRoot 'results/R010_MAIN'
$encoding = New-Object System.Text.UTF8Encoding($false)
function WriteNew([string]$name, [string]$content) {
  $path = Join-Path $out $name
  $stream = [System.IO.File]::Open($path, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write)
  try { $bytes=$encoding.GetBytes($content); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
function Entry([string]$path,[string]$scope,[string]$range,[string]$use,[string]$evidence) {
  $f=Get-Item -LiteralPath $path
  [ordered]@{path=$path.Replace('\','/');sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower();bytes=$f.Length;scope=$scope;reading_range=$range;dependency_use=$use;evidence=$evidence}
}
$catalog=Get-Content -Raw input/EXACT_INPUTS.json | ConvertFrom-Json
$refRoot='data/cb2d/CB2D-R001-20261016.refs/'
$checks=@($catalog.files | ForEach-Object {
  $path=$refRoot+$_.reference_path
  $f=Get-Item -LiteralPath $path
  $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()
  [ordered]@{path=$path;fixed_commit=$_.fixed_commit;expected_sha256=$_.sha256;actual_sha256=$hash;expected_bytes=$_.bytes;actual_bytes=$f.Length;match=($hash -eq $_.sha256 -and $f.Length -eq $_.bytes)}
})
if (@($checks | Where-Object {-not $_.match}).Count) { throw 'Reference mismatch; no metadata certification.' }
$scopes=@{
 'R001/DEPENDENCIES.md'=@('FULL','all','Dependency index and historical audit boundaries; not proof substitute')
 'R001/math/C/ACTIVE_FILLED_CELLS.md'=@('FULL','all','Complete X2 geometry, finite cells, hidden fluid, H1_0 spaces, envelope source')
 'R001/math/ROOT_TWO_PHASE_CONTACT_001.md'=@('FULL','all','Two real phases, exact orders and angular restriction')
 'R001/math/ROOT_ERRATA_001.md'=@('FULL','all','Real rescaling only; exposed-sector dependency; stale annotations')
 'R001/reviews/ROOT_ADJUDICATION.md'=@('FULL','all','Exact scope and report hashes; no promotion to new draft')
 'R001/math/C/STREAM_VORTEX_PROPOSITION.md'=@('FULL','all','Old vortex limitation and exact nonphysical two-phase square used for positivity test')
 'R001/math/B/BOUNDARY_JET_PROOF_001.md'=@('FULL','all','Self-contained finite-order proof, normal monomial, original-plane phase independence')
 'R001/math/C/EXPOSED_GEOMETRY_DRAFT.md'=@('FULL','all','Exposed contact and complete graph; stale BO debt superseded by full B proof')
 'R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md'=@('FULL','all','Expanded frequency proof cross-check; no reading claim for absent historical C033')
 'R001/math/ROOT_FULL_SOURCE_RADIATION_001.md'=@('FULL','all','2D optical normalization and strictness boundary; current matrix constants also recomputed')
 'R001/reviews/pde_review/FIRST_REPORT.md'=@('PARTIAL','lines 1-133 and 190-end; intervening headings inspected only','S1-S4 exact review scope and final limits; S5-S7 not reread')
 'R001/reviews/physics_review/FIRST_REPORT.md'=@('PARTIAL','lines 1-131 and 168-end; intervening headings inspected only','S1-S4 physical/domain/quantifier scope and final limits; S5-S7 not reread')
 'R001/PLANAR_STARTING_IDENTITIES.md'=@('FULL','all','Original conventions and warnings; old speculative q-zero language not used over mature BO')
 'R009/REPORT.md'=@('FULL','all','Restore old completed attacks and exact open status')
 'R009/REPORT_SCOPE_NOTE_001.md'=@('FULL','all','Zero pairing concerns correction I, not full trace g')
 'R009/PROOF_INVENTORY.md'=@('FULL','all','Version/source and review boundaries only')
 'R009/REVIEW_SCOPE.md'=@('FULL','all','Distinct R1/R2 finite objects, not whole-branch two reviews')
 'R009/DEPENDENCIES.md'=@('INDEX_ONLY','catalog path/hash only','No new body reading or mathematical import')
 'R009/RESUME.md'=@('INDEX_ONLY','catalog path/hash only','No new body reading or mathematical import')
 'R009/results/frozen/MAIN_004/PERSONAL_CONFLUENCE_004.md'=@('REUSED_PRIOR_FULL_READ','prior same-native-session full read; current hash equality only','D-W=2U and exact full-source failure boundary; no reopened route')
 'R009/results/frozen/MAIN_002/ACTUAL_OVAL_COVARIANCE_002.md'=@('REUSED_PRIOR_FULL_READ','prior same-native-session full read; current hash equality only','Single-source matrix is not two-source tensor; no new higher asymptotic')
 'R009/results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md'=@('REUSED_PRIOR_FULL_READ','prior same-native-session authored/read full object; current hash equality only','Exact final old verdict and scope; same content hash 006688d2...')
 'R009/results/frozen/C_001/PERSONAL_DERIVATION_001.md'=@('PARTIAL','lines 25-177; headings found by rg elsewhere','Original compact difference and hidden real cross energy; exclude renamed positive-resolvent attack')
 'R008/DIRECT_N2X2_001.md'=@('PARTIAL','lines 169-246; headings found by rg elsewhere','Old full stress and pressure matrix scopes; not imported as new result')
}
$records=New-Object System.Collections.Generic.List[object]
foreach($r in $catalog.files) {
  $spec=$scopes[$r.reference_path]
  if(-not $spec){throw ('Missing reading scope: '+$r.reference_path)}
  $evidence='Visible native exec read during current R010 MAIN001, with smaller follow-up for truncated aggregate sections.'
  if($spec[0] -eq 'INDEX_ONLY'){$evidence='Only catalog listing and actual byte/hash check; not full reading.'}
  if($spec[0] -eq 'REUSED_PRIOR_FULL_READ'){$evidence='Historical full reading/author work in the same native conversation; exact hash rechecked in this cwd. Historical raw read ledger is not newly acquired or replayed here.'}
  $records.Add((Entry ($refRoot+$r.reference_path) $spec[0] $spec[1] $spec[2] $evidence))
}
$inputUses=@{
 'AGENTS.md'='Current local instructions and R010 override'
 'input/USER_INSTRUCTION.md'='Complete current user authorization'
 'input/TASK.md'='Whole stage/round mathematical priorities and stopping limits'
 'input/REVIEW_AND_SOURCES.md'='Exact historical scope screen and unaccepted phase starting point'
 'input/PROJECT_BINDING.json'='Same supplied main/problem/Goal binding; not a Goal action'
 'input/RUN_CLOCK.json'='Unique unchanged T0 and hard end'
 'input/FAILURE_AND_PERSISTENCE_LIMITS.md'='No memory/search retry or direct memory storage'
 'input/EXACT_INPUTS.json'='Exact fixed-reference catalog, not reading proof'
 'input/USER_INSTRUCTION_BINDING.json'='Supplied user-archive byte binding'
 'input/TASK_VERIFICATION.json'='Supplied fixed task verification; local hashes independently compared'
 'input/ENVIRONMENT_READONLY.json'='Coordinator-supplied version/health record only; no native service action'
 'input/MANIFEST.json'='Task byte manifest; prepared status is historical, not current verdict'
 'data/cb2d/CB2D-R001-20261016.md'='Unchanged full authoritative mathematical problem'
 '.agents/skills/direct-proving/SKILL.md'='Direct attempt and explicit stuck line; user file-only override of memory steps'
 '.agents/skills/identify-key-failures/SKILL.md'='Exact failure synthesis, no generic impossibility'
 '.agents/skills/construct-counterexamples/SKILL.md'='Only abstract positivity lemma test, no physical matching'
}
foreach($path in ($inputUses.Keys | Sort-Object)) {
  $records.Add((Entry $path 'FULL' 'all' $inputUses[$path] 'Visible current-turn local read. Filesystem-only; no external path or protected payload.'))
}
$taskReceipt=Get-Content -Raw input/TASK_VERIFICATION.json | ConvertFrom-Json
$taskChecks=@($taskReceipt.checks | ForEach-Object {
  $path='input/'+[System.IO.Path]::GetFileName($_.path)
  $h=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()
  [ordered]@{path=$path;sha256=$h;expected_sha256=$_.sha256;match=($h -eq $_.sha256 -and (Get-Item -LiteralPath $path).Length -eq $_.bytes)}
})
if(@($taskChecks | Where-Object {-not $_.match}).Count){throw 'Task mismatch'}
$now=[DateTime]::UtcNow.ToString('o')
$ledger=[ordered]@{
 round='CB2D-R010';stage='MAIN001';created_utc=$now;problem_id='cb2d/CB2D-R001-20261016';main_run_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';activation='CB2D-R010-20261019T074408Z-a723e674';cwd=$taskRoot
 reading_note='Hashing is not reading. Full/partial/index/historical reuse are separated. Aggregate truncation was repaired by smaller reads for the ranges claimed. This is a newly generated reading ledger, not reconstructed raw tool output.'
 reference_checks=$checks;task_checks=$taskChecks;records=@($records.ToArray())
 historical_limits='R005 C nineteen antecedents not reread; prior scope only, not a new premise of current algebra. No new acceptance of R007/R008 chains. Original reviewer scopes retained.'
 no_memory_retry=$true;no_search_retry=$true;native_memory_success_claimed=$false;new_external_theorems=@()
}
WriteNew 'READ_LEDGER_001.json' (($ledger | ConvertTo-Json -Depth 12)+"`n")
$state=[ordered]@{
 round='CB2D-R010';stage='MAIN001';created_utc=$now;RH_MODE='RETHLAS_ONLY';history_visibility='current fixed packet plus exact same-session hash-verified prior readings';problem_id='cb2d/CB2D-R001-20261016';main_run_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';activation='CB2D-R010-20261019T074408Z-a723e674'
 clock=@{T0='2026-10-19T07:44:08+00:00';HARD_END='2026-10-19T13:44:08+00:00';reset=$false}
 model=@{requested='gpt-6-astra';reasoning_effort_requested='ultra';evidence='current visible task, local AGENTS and supplied binding; no new model launch';backend_weights='UNKNOWN'}
 verdict='CHECKPOINT';stage_return_ends_round=$false;mathematical_status='AUTHOR_RESEARCH';grades=@{T='NONE';S='NONE';I='NONE';D='complete attempts and scoped method diagnostics'};new_actual_classes_excluded=0
 target_status=@{M='UNPROVED';N2='UNPROVED';X2='UNPROVED';CB2D='UNPROVED'}
 completed_attempts=@('Original two-wall/envelope full complex source reaction matrix, all cell blocks and retained hidden-field energy','Different exact-frequency complex exponential source moments, actual two-edge signs, cutoff volume and original-plane Cauchy cancellation')
 abstract_test=@{scope='Nonphysical shifted two-phase square eigenfields';result='weakened nonradiating-source positivity implication fails';physical_counterexample=$false}
 strongest_formula='Z=-F(d)11*+[[0,c,0],[conj(c),0,0],[0,0,0]], c=integral_H(grad U1.grad conj U2-k^2 U1 conj U2)'
 first_open_arrow='Original unit-plane/two-complete-wall simultaneous source realization excludes the nonzero complete X2 cell source system; the retained hidden reaction and complete Cauchy budget remain compatible.'
 next_decision='Continue first confluence on exact A/B frozen full texts; test actual edge/vertex information against explicit nonlocal original-source realization, including H empty. No repetition of higher local moments or R009 default reflection closure.'
 scope_corrections=@('log-kernel sup only on fixed compact source set','uniform corner exponential bound only for tau bounded away from k/2, e.g. tau>=k')
 inherited_scopes='R005 C same-source/S/original-mu positive Mixed only; R008 finite base / whole-open / conditional mu conclusions unchanged; no fresh whole-chain audit.'
 not_performed=@('memory/search retry','direct memory database write','model/child launch','whole-problem verifier','Goal/control action','Git/publication','service/configuration change','auxiliary physical scattering','physical matching optimization')
 review_status=@{new_proofs='NOT_INDEPENDENTLY_REVIEWED';whole_rethlas='NOT_COVERED';horizon_lean='NOT_COVERED';A_B_C_current_outputs='not supplied/read at this checkpoint'}
}
WriteNew 'STATE_DELTA_001.json' (($state | ConvertTo-Json -Depth 10)+"`n")
$names=@('PERSONAL_DERIVATION_001.md','SCOPE_ADDENDUM_001.md','KEY_FORMULA_001.md','RESULT_001.md','DEPENDENCIES_001.md','DEPENDENCY_GRAPH.mmd','READ_LEDGER_001.json','STATE_DELTA_001.json','finalize_packet_001.ps1')
$lines=@($names | ForEach-Object {((Get-FileHash -LiteralPath (Join-Path $out $_) -Algorithm SHA256).Hash.ToLower())+'  '+$_})
WriteNew 'CHECKSUMS.sha256' (($lines -join "`n")+"`n")
[ordered]@{created_utc=$now;reference_checks=$checks.Count;reference_errors=0;task_checks=$taskChecks.Count;read_records=$records.Count;checksummed_files=$names.Count;verdict='CHECKPOINT';output='results/R010_MAIN'} | ConvertTo-Json
