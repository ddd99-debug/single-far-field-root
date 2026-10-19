# Create-only PowerShell finalizer. Variant 001 Python source remains unchanged.
# No Git, service, model, network, native-memory or control-state operations.
$ErrorActionPreference='Stop'
$workspaceRoot=[IO.Path]::GetFullPath((Get-Location).Path)
$outputRoot=[IO.Path]::GetFullPath((Join-Path $workspaceRoot 'results/R009_A'))
$referencePrefix='data/cb2d/CB2D-R001-20261016.refs/'
$recordedAt=[DateTimeOffset]::UtcNow.ToString('o')
function Checked-Path([string]$Relative) {
    $resolved=[IO.Path]::GetFullPath((Join-Path $workspaceRoot $Relative))
    if (-not $resolved.StartsWith($workspaceRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Read outside workspace' }
    return $resolved
}
function Read-Json([string]$Relative) { Get-Content -LiteralPath (Checked-Path $Relative) -Raw | ConvertFrom-Json -Depth 100 }
function Write-New([string]$Name,$Value) {
    $path=Checked-Path ('results/R009_A/'+$Name)
    if (-not $path.StartsWith($outputRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Write outside output directory' }
    $content=if ($Value -is [string]) {$Value} else {$Value|ConvertTo-Json -Depth 30}
    $bytes=[Text.UTF8Encoding]::new($false).GetBytes($content.TrimEnd()+"`n")
    $stream=[IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
    try {$stream.Write($bytes,0,$bytes.Length)} finally {$stream.Dispose()}
}
$expected=@{}
$oldIndex=Read-Json ($referencePrefix+'BASELINE_INDEX.json')
foreach($item in $oldIndex.files) {
    $expected[$item.local_reference.Replace('\','/')]=@{sha256=$item.sha256;bytes=$item.bytes;basis='provided BASELINE_INDEX metadata';reference_commit=$item.baseline_commit}
}
$r008Index=Read-Json 'input/R008_EXACT_INPUTS.json'
foreach($item in $r008Index.files) {
    $expected[$referencePrefix+$item.path]=@{sha256=$item.sha256;bytes=$item.bytes;basis='input/R008_EXACT_INPUTS.json';reference_commit=$item.fixed_commit}
}
$taskVerification=Read-Json 'input/TASK_VERIFICATION.json'
foreach($item in $taskVerification.checks) {
    $expected['input/'+[IO.Path]::GetFileName($item.path)]=@{sha256=$item.sha256;bytes=$item.bytes;basis='provided TASK_VERIFICATION.json; not a live Git check'}
}
$instructionBinding=Read-Json 'input/USER_INSTRUCTION_BINDING.json'
$expected['input/USER_INSTRUCTION.md']=@{sha256=$instructionBinding.sha256;bytes=$instructionBinding.bytes;basis='USER_INSTRUCTION_BINDING.json'}
$binding=Read-Json 'input/PROJECT_BINDING.json'
$expected['data/cb2d/CB2D-R001-20261016.md']=@{sha256=$binding.problem_sha256;basis='PROJECT_BINDING.json'}
$specs=[Collections.Generic.List[object]]::new()
function Add-Read([string]$Path,[string]$Mode,[string]$Purpose,[string]$Evidence,[int]$Through=0) {
    $specs.Add(@{path=$Path;read_mode=$Mode;purpose=$Purpose;visible_display_evidence=$Evidence;through=$Through})
}
foreach($name in @('USER_INSTRUCTION.md','TASK.md','MATH_AND_SOURCES.md','PROJECT_BINDING.json','RUN_CLOCK.json','MEMORY_CONTINUITY_LIMIT.md')) {
    Add-Read ('input/'+$name) 'FULL_TEXT_READ_THIS_CONTEXT' 'Mandatory initial R009 input' '85fc9c: complete combined display'
}
Add-Read 'data/cb2d/CB2D-R001-20261016.md' 'FULL_TEXT_READ_THIS_CONTEXT' 'Unchanged original problem' '7e58f4: complete problem at start; subsequent oversized index display not counted full'
foreach($name in @('MANIFEST.json','TASK_VERIFICATION.json','USER_INSTRUCTION_BINDING.json')) {
    Add-Read ('input/'+$name) 'FULL_TEXT_READ_THIS_CONTEXT' 'Local binding metadata, no live Git assertion' '6a02ea'
}
Add-Read 'input/R008_EXACT_INPUTS.json' 'INDEX_OR_METADATA_ONLY' 'Exact-entry parsing and hash bindings; not full prose reading' '7e58f4/a9af3c oversized displays; metadata parsed programmatically'
Add-Read ($referencePrefix+'BASELINE_INDEX.json') 'INDEX_OR_METADATA_ONLY' 'Old exact-entry binding metadata' '6a02ea keys, ca1c7e one entry, programmatic lookup'
foreach($skill in @('obtain-immediate-conclusions','search-math-results','construct-counterexamples')) {
    Add-Read ('.agents/skills/'+$skill+'/SKILL.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Locally applied skill; native persistence stopped after refusal' '6ce0a8'
}
foreach($relative in @('R008/REPORT.md','R008/PROOF_INVENTORY.md','R007/PROOF_INVENTORY.md')) {
    Add-Read ($referencePrefix+$relative) 'FULL_TEXT_READ_THIS_CONTEXT' 'Index before targeted proof reading; historical state' '6ce0a8'
}
Add-Read ($referencePrefix+'R008/results/frozen/MAIN_001/PERSONAL_DERIVATION_001_v2.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Exact original-mu and full-source proof scope' '49859c complete body'
Add-Read ($referencePrefix+'R008/results/frozen/R1_MU_REVIEW_RESUME_004/FIRST_REPORT_001.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Accurate R1 first report and reconstructed chain' '3fdd3c complete body'
Add-Read ($referencePrefix+'R008/results/frozen/R2_AUDIT_CLOSE_003/FIRST_REPORT_001.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Accurate R2 first report and reconstructed chain' '9d1612 complete body'
foreach($relative in @('R008/results/frozen/R1_MU_REVIEW_RESUME_004/REVIEW_SCOPE_001.md','R008/results/frozen/R2_AUDIT_CLOSE_003/REVIEW_SCOPE_001.md')) {
    Add-Read ($referencePrefix+$relative) 'FULL_TEXT_READ_THIS_CONTEXT' 'Precisely limited prior audit scopes' '950b57 complete scope files'
}
Add-Read ($referencePrefix+'R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Complete actual fixed-history collar continuation and source boundaries' '1426c3 through at least line 325; 950b57 lines 326-end repairs oversized display'
Add-Read ($referencePrefix+'R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Exact historical nonauthor scope, not a new audit' '950b57 lines 1-180, introductory truncation repaired 0465ae 1-35; 69d5d4 166-215; ca1c7e 181-end'
Add-Read ($referencePrefix+'R008/results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md') 'SELECTED_LINES_READ' 'Finite-base and whole-OPEN adoption scope only' '49859c first 220 lines' 220
Add-Read ($referencePrefix+'R008/results/frozen/MAIN_005/FINAL_CLAIM_LEDGER_005.json') 'FULL_TEXT_READ_THIS_CONTEXT' 'Final historical state, no canonical update' '0465ae through at least 218; 69d5d4 219-283 repair; e2d2b6 261-end'
Add-Read ($referencePrefix+'R008/results/frozen/MAIN_003/PERSONAL_DERIVATION_003.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Complete annular cut proof and final reference conversion, exact w-domain' 'b1314f entire body including section 7'
Add-Read ($referencePrefix+'R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Preserve original C scope, nineteen antecedents not reaudited' '69d5d4 complete first file'
Add-Read ($referencePrefix+'R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Complete E/Ec/J/log and original product source conventions' '69d5d4 complete body except small truncated paragraph; 146467 111-end repairs it'
Add-Read ($referencePrefix+'R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Original full sources, fixed endpoints, actual integers and jumps' '146467 lines 1-170; f40e0b lines 171-end'
Add-Read ($referencePrefix+'R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Exact 2D optical normalization; no Pharos original imported' '146467 entire body'
Add-Read ($referencePrefix+'R007/results/frozen/MAIN_002/PERSONAL_DERIVATION_002.md') 'FULL_TEXT_READ_THIS_CONTEXT' 'Do not rediscover prior annihilator/alignment failure' 'f40e0b 1-157; e2d2b6 158-428; d66c45 429-end'
Add-Read ($referencePrefix+'R008/results/frozen/C_001/DIRECT_N2X2_001.md') 'INDEX_OR_METADATA_ONLY' 'Headings/pattern search for overlap; no theorem from this full body imported' '0465ae and 69d5d4 rg matches only'
$records=[Collections.Generic.List[object]]::new()
$boundCount=0
foreach($spec in $specs) {
    $path=Checked-Path $spec.path
    $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    $length=(Get-Item -LiteralPath $path).Length
    $lineCount=@(Get-Content -LiteralPath $path).Count
    $bound=$expected[$spec.path]
    if($null -ne $bound) {
        if($hash -ne $bound.sha256.ToLowerInvariant()) {throw ('Hash mismatch: '+$spec.path)}
        if($bound.ContainsKey('bytes') -and $length -ne $bound.bytes) {throw ('Byte mismatch: '+$spec.path)}
        $boundCount++
    }
    $ranges=@()
    if($spec.read_mode -eq 'FULL_TEXT_READ_THIS_CONTEXT') {$ranges=@(@{from=1;to=$lineCount})}
    if($spec.read_mode -eq 'SELECTED_LINES_READ') {$ranges=@(@{from=1;to=$spec.through})}
    $records.Add([ordered]@{path=$spec.path;sha256=$hash;bytes=$length;lines=$lineCount;read_mode=$spec.read_mode;covered_lines=$ranges;purpose=$spec.purpose;visible_display_evidence=$spec.visible_display_evidence;expected_binding=$bound;binding_matches=if($null -ne $bound){$true}else{$null};old_other_context_read_reused=$false})
}
Write-New 'READ_LEDGER_001.json' ([ordered]@{
    created_utc=$recordedAt;role='A';activation_id=$binding.activation_id;workspace_root=$workspaceRoot;records=$records.ToArray()
    time_note='Retrospective ledger from actual visible displays; no per-call timestamps invented.'
    truncation_note='Oversized tree/index displays are not full reads. Proof truncation repairs are explicitly recorded.'
    not_claimed_read=@('R005 C nineteen-antecedent chain','R008 A004 full finite-base chain','MAIN005 after line 220','complete R008 C physical-domain body','outside-workspace skills/config','new external paper proofs')
    canonical_claim_promotion=$false
})
Write-New 'INPUT_INTEGRITY_001.json' ([ordered]@{created_utc=$recordedAt;original_problem_hash_matches=$true;checked_entry_count=$records.Count;bound_entry_count=$boundCount;mismatches=@();r008_baseline=$r008Index.baseline;task_commit_from_provided_binding=$binding.fixed_task_commit;live_github_or_git_check_performed=$false;integrity_is_not_mathematical_verification=$true})
$state=Read-Json 'results/R009_A/STATE_DELTA_001.json'
$mathLog=Read-Json 'results/R009_A/MATH_CHECKS_RAW_001.json'
if($state.terminal_verdict -ne 'CHECKPOINT' -or $state.grade -ne 'D') {throw 'Wrong status'}
if(@($mathLog.checks|Where-Object {-not $_.passed}).Count -ne 0) {throw 'Failed limited algebra check'}
$required=@('PERSONAL_DERIVATION_001.md','RESULT_001.md','READ_LEDGER_001.json','STATE_DELTA_001.json','DEPENDENCY_GRAPH.mmd','MATH_CHECKS_RAW_001.json','math_checks_002.ps1','NATIVE_INTERFACE_LIMIT_001.json','WORKLOG_001.md')
foreach($name in $required) {if(-not (Test-Path -LiteralPath (Checked-Path ('results/R009_A/'+$name)) -PathType Leaf)){throw ('Missing '+$name)}}
foreach($file in Get-ChildItem -LiteralPath $outputRoot -File -Filter '*.json') {Get-Content -LiteralPath $file.FullName -Raw|ConvertFrom-Json -Depth 100|Out-Null}
Write-New 'SELF_CHECK_001.md' @'
# Author self-check 001

This is the same author's check, not an independent nonauthor audit.

- Rechecked material versus annular normals in (3.3), (4.4), (5.1).
- Rechecked both characteristic logarithms. The interior endpoint has radial coefficient one half; its cut winding sign is explicit.
- The outer ii zero is used only for the source layer; the original physical annular U(y) survives.
- Fixed-END nu and every source-arc correction remain; Jordan closure gives no closed root/deck/germ.
- Rechecked the original optical 1/(8pi), all four phase entries, and observation -d versus new incidence.
- The lower bound does not assert that an actual collar provides a forbidden homogeneous separating lifting.
- The completed full-kernel substitution retains the exact compensation, not zero residual.
- Full resonance is kept, and X2 hidden fluid is not identified by a strictly nested annular argument.
- The interval diagnostic is explicitly not a planar physical scattering pair.
- No T/S/I claim, whole-problem blueprint, independent acceptance, Rethlas-service or Lean claim.

Exact rational coefficient and sign checks passed in math_checks_002.ps1. The Python variant returned exit 1 with no stdout and did not produce a result; its source and the execution limitation are preserved. The Python finalizer was not executed. No environment change was made. Local binding/hash checks passed; neither those nor finite algebra checks certify the mathematical derivations.

The single open arrow remains the original-source/global-same-S incompatibility in the derivation and RESULT. No new task or next round was started.
'@
Write-New 'ARTIFACT_QA_001.json' ([ordered]@{created_utc=$recordedAt;required_artifacts_present=$true;json_parse_checks='PASS';exact_algebra_checks='PASS_LIMITED_SCOPE';input_hash_checks='PASS';native_memory_success=$false;independent_review=$false;whole_problem_verified=$false;only_new_output_directory='results/R009_A/';writes_outside_output_directory_by_this_script=$false;read_ledger_source_count=$records.Count;remaining_first_open_arrow=$state.first_open_arrow})
$checksumLines=[Collections.Generic.List[string]]::new()
foreach($file in Get-ChildItem -LiteralPath $outputRoot -File|Sort-Object Name) {
    if($file.Name -ne 'CHECKSUMS.sha256') {
        $checksumLines.Add((Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$file.Name)
    }
}
Write-New 'CHECKSUMS.sha256' ($checksumLines -join "`n")
[ordered]@{created_utc=$recordedAt;source_records=$records.Count;bound_records=$boundCount;input_hash_mismatches=0;checksummed_artifacts=$checksumLines.Count;terminal_verdict='CHECKPOINT';grade='D';independent_mathematical_verification=$false}|ConvertTo-Json
