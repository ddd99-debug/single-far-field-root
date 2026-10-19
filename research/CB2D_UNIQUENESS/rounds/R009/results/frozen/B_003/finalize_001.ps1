$ErrorActionPreference = 'Stop'
$workspacePath = (Get-Location).Path
$outputPath = [IO.Path]::GetFullPath((Join-Path $workspacePath 'results/R009_B'))
$utf8 = [Text.UTF8Encoding]::new($false)
function Write-Fresh([string]$Name,[string]$Text) {
  $targetPath = [IO.Path]::GetFullPath((Join-Path $outputPath $Name))
  if (-not $targetPath.StartsWith($outputPath + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Output escaped lane directory' }
  $stream = [IO.File]::Open($targetPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
  try { $dataBytes=$utf8.GetBytes($Text); $stream.Write($dataBytes,0,$dataBytes.Length) } finally { $stream.Dispose() }
}
$ref = 'data/cb2d/CB2D-R001-20261016.refs/'
$r8 = $ref + 'R008/'
$full = @(
 'input/USER_INSTRUCTION.md','input/TASK.md','input/MATH_AND_SOURCES.md',
 'input/PROJECT_BINDING.json','input/RUN_CLOCK.json','input/MEMORY_CONTINUITY_LIMIT.md',
 'data/cb2d/CB2D-R001-20261016.md',
 'input/ENVIRONMENT_READONLY.json','input/MANIFEST.json','input/TASK_VERIFICATION.json','input/USER_INSTRUCTION_BINDING.json',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md','.agents/skills/search-math-results/SKILL.md',
 '.agents/skills/direct-proving/SKILL.md','.agents/skills/construct-counterexamples/SKILL.md'
)
$full += @('REPORT.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md',
 'results/frozen/A_RESUME_003/A004_FULL_DERIVATION.md',
 'results/frozen/MAIN_003/PERSONAL_DERIVATION_003.md',
 'results/frozen/MAIN_003/LATE_INPUT_ADJUDICATION_003.md',
 'results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md',
 'results/frozen/MAIN_005/FINAL_CLAIM_LEDGER_005.json',
 'results/frozen/MAIN_001/PERSONAL_DERIVATION_001_v2.md',
 'results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/FIRST_REPORT_002.md',
 'results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/REVIEW_SCOPE_002.md',
 'results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/BINDING_002.json',
 'results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/INDEPENDENT_RECONSTRUCTION_002.md'
) | ForEach-Object { $r8+$_ }
$full += @(
 $ref+'R002/results/math/M_GLOBAL_LOG_LIFT_004.md'
 $ref+'R003/results/math/M_ANGULAR_ARRIVALS_001.md'
 $ref+'R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md'
)
$partial = @(
 @{path=$r8+'results/frozen/MAIN_002/PERSONAL_DERIVATION_002_v2.md';coverage='Lines 1-181 complete; heading/keyword index for remaining file only';reason='Full-source return and exact conditional survival scope'},
 @{path=$r8+'results/frozen/C_001/DIRECT_N2X2_001.md';coverage='Lines 169-246 complete plus heading/keyword search snippets';reason='Avoid claiming the previous stress/radiation moment as new; no full body reading claimed'},
 @{path='input/R008_EXACT_INPUTS.json';coverage='Whole JSON machine parsed to select paths and verify hashes; initial display truncated; not full semantic reading';reason='Exact baseline binding/index'},
 @{path='input/INPUT_VERIFICATION.json';coverage='Display truncated; whole JSON parsed during final metadata check, not full semantic reading';reason='Operational metadata only; not mathematical authority'}
)
$exact = Get-Content -LiteralPath input/R008_EXACT_INPUTS.json -Raw | ConvertFrom-Json
$expected=@{}
foreach($entry in $exact.files){ $expected[$entry.path]=$entry }
$binding = Get-Content -LiteralPath input/PROJECT_BINDING.json -Raw | ConvertFrom-Json
$inputCheck = Get-Content -LiteralPath input/INPUT_VERIFICATION.json -Raw | ConvertFrom-Json
$taskManifest = Get-Content -LiteralPath input/MANIFEST.json -Raw | ConvertFrom-Json
$records=[Collections.Generic.List[object]]::new()
$errors=[Collections.Generic.List[string]]::new()
function Read-Record([string]$path,[string]$mode,[string]$coverage,[string]$reason) {
  $resolved=(Resolve-Path -LiteralPath $path).Path
  if (-not $resolved.StartsWith($workspacePath+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Read escaped workspace'}
  $item=Get-Item -LiteralPath $resolved
  $hash=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
  $want=$null
  if($path.StartsWith($ref)){$key=$path.Substring($ref.Length);if($expected.ContainsKey($key)){$want=$expected[$key]}}
  $match=$null
  if($null -ne $want){$match=($hash -eq $want.sha256 -and $item.Length -eq $want.bytes);if(-not $match){$errors.Add($path)}}
  $records.Add([ordered]@{path=$path;sha256=$hash;bytes=$item.Length;read_mode=$mode;coverage=$coverage;purpose=$reason;expected_binding_sha256=if($null -ne $want){$want.sha256}else{$null};exact_binding_match=$match;prior_context_full_read_reused=$false})
}
foreach($path in $full){
 $coverage='Complete new read in this B context'
 if($path.EndsWith('MAIN_003/PERSONAL_DERIVATION_003.md')){$coverage='Complete after initial combined output truncation was repaired by explicit lines 208-311; all other sections visible in initial return'}
 Read-Record $path 'FULL_NEW_READ' $coverage 'Specified task/source or directly bearing proof/skill'
}
foreach($entry in $partial){Read-Record $entry.path 'PARTIAL_OR_INDEX_ONLY' $entry.coverage $entry.reason}
$problemRecord=$records | Where-Object {$_.path -eq 'data/cb2d/CB2D-R001-20261016.md'}
if($problemRecord.sha256 -ne $binding.problem_sha256){$errors.Add('Original problem binding')}
foreach($entry in $taskManifest.files){
 $path='input/'+$entry.path
 $item=Get-Item -LiteralPath $path
 if($item.Length -ne $entry.bytes -or (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.sha256){$errors.Add($path)}
}
if($errors.Count){throw ('Input integrity mismatch: '+($errors -join ', '))}
$ledger=[ordered]@{
 recorded_utc=[DateTimeOffset]::UtcNow.ToString('o');round='R009';role='B';problem_id=$binding.problem_id;
 activation_id=$binding.activation_id;RH_MODE='RETHLAS_ONLY';history_visibility='history-aware; local supplied input and copied refs only';
 workspace_boundary=$workspacePath;actual_reference_root=$ref;
 no_full_prior_context_reuse_claimed=$true;all_old_rounds_reread=$false;
 native_memory_may_lag=$true;native_persistence_rejected_once_and_stopped=$true;
 note='Hashes do not imply full reading or mathematics acceptance. R1 target is nested FINITE_BASE_AUDIT_002, not old top-level FIRST_REPORT_001. B002/R2 P-zero bodies not used/read. No nineteenth-antecedent C reaudit.';
 input_binding_mismatches=@($errors);entries=@($records)
}
Write-Fresh 'READ_LEDGER_001.json' ($ledger|ConvertTo-Json -Depth 20)
$stateText=Get-Content -LiteralPath (Join-Path $outputPath 'STATE_DELTA_001.json') -Raw
Write-Fresh 'STATE_DELTA.json' $stateText
$algebra=Get-Content -LiteralPath (Join-Path $outputPath 'ALGEBRA_RAW_LOG_002.json') -Raw | ConvertFrom-Json
$required=@('PERSONAL_DERIVATION_001.md','RESULT_001.md','RESULT.md','READ_LEDGER_001.json','STATE_DELTA_001.json','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','NATIVE_PERSISTENCE_FAILURE_001.json')
foreach($name in $required){if(-not(Test-Path -LiteralPath (Join-Path $outputPath $name))){throw "Missing required $name"}}
$qa=[ordered]@{
 recorded_utc=[DateTimeOffset]::UtcNow.ToString('o');terminal_verdict='CHECKPOINT';grade='D';
 input_records=$records.Count;full_new_read_records=$full.Count;partial_or_index_records=$partial.Count;
 exact_R008_bound_records=@($records|Where-Object {$_.exact_binding_match -eq $true}).Count;
 input_binding_mismatches=@($errors);required_outputs_present=$true;
 exact_algebra_result=$algebra.result;algebra_scope=$algebra.scope;
 no_whole_target_verification=$true;no_old_R008_memory_retry=$true;native_memory_success_claimed=$false;
 manifest_note='CHECKSUMS.sha256 excludes itself. Input integrity and formal algebra are not mathematical chain certification.';
 T0_utc=$binding.T0_utc;HARD_END_utc=$binding.HARD_END_utc;
 finished_before_hard_end=([DateTimeOffset]::UtcNow -lt [DateTimeOffset]::Parse($binding.HARD_END_utc));
 round_ended=$false
}
Write-Fresh 'ARTIFACT_QA_001.json' ($qa|ConvertTo-Json -Depth 12)
$items=Get-ChildItem -LiteralPath $outputPath -File | Sort-Object Name
$hashLines=foreach($item in $items){$h=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant(); "$h  $($item.Name)"}
Write-Fresh 'CHECKSUMS.sha256' (($hashLines -join "`n")+"`n")
$readback=Get-Content -LiteralPath (Join-Path $outputPath 'CHECKSUMS.sha256')
$verified=0
foreach($line in $readback){
 $parts=$line -split '  ',2
 if($parts.Count -ne 2){throw 'Malformed manifest row'}
 $h=(Get-FileHash -LiteralPath (Join-Path $outputPath $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
 if($h -ne $parts[0]){throw ('Manifest mismatch: '+$parts[1])}
 $verified++
}
[ordered]@{status='PASS_ARTIFACT_INTEGRITY_ONLY';files_verified=$verified;read_records=$records.Count;full_new_read_records=$full.Count;bound_R008_files=$qa.exact_R008_bound_records;input_mismatches=$errors.Count;algebra=$algebra.result;before_hard_end=$qa.finished_before_hard_end;terminal_verdict='CHECKPOINT';grade='D';round_ended=$false}|ConvertTo-Json
