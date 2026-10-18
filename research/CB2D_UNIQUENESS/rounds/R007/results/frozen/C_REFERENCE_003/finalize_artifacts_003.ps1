$ErrorActionPreference='Stop'
$workspaceRoot=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$outputRoot=(Resolve-Path -LiteralPath $PSScriptRoot).Path
function Inside([string]$relative){
    $target=[IO.Path]::GetFullPath((Join-Path $workspaceRoot $relative))
    if(-not $target.StartsWith($workspaceRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw "Outside workspace: $relative"}
    return $target
}
function Hash([string]$relative){return (Get-FileHash -LiteralPath (Inside $relative) -Algorithm SHA256).Hash.ToLowerInvariant()}
$finalPath='input/frozen_A002_final/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md'
$earlierPath='input/earlier_A002_review_object/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md'
if((Hash $finalPath) -ne '113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21'){throw 'Final author hash changed'}
if((Get-Item -LiteralPath (Inside $finalPath)).Length -ne 36141){throw 'Final author size changed'}
if((Hash $earlierPath) -ne 'd72e1d8adeb4afcc3f6045e60867ac3c518784b658adddf7a1a15c122f5626cc'){throw 'Earlier snapshot hash mismatch'}
$before=@(Get-Content -LiteralPath (Inside $earlierPath))
$after=@(Get-Content -LiteralPath (Inside $finalPath))
$patch=@(Get-Content -LiteralPath (Inside 'input/A002_author_delta/DIFF.patch'))
$built=[System.Collections.Generic.List[string]]::new()
$cursor=0
$patchIndex=0
$hunks=0
while($patchIndex -lt $patch.Count){
    $line=$patch[$patchIndex]
    if($line -notmatch '^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@'){
        $patchIndex++
        continue
    }
    $oldStart=[int]$Matches[1]-1
    $oldCount=if($Matches[2]){[int]$Matches[2]}else{1}
    $newCount=if($Matches[4]){[int]$Matches[4]}else{1}
    while($cursor -lt $oldStart){$built.Add($before[$cursor]);$cursor++}
    $oldUsed=0
    $newUsed=0
    $patchIndex++
    while($patchIndex -lt $patch.Count -and -not $patch[$patchIndex].StartsWith('@@ ')){
        $line=$patch[$patchIndex]
        if($line.Length -eq 0){$patchIndex++;continue}
        $prefix=$line.Substring(0,1)
        $body=$line.Substring(1)
        if($prefix -eq ' ' -or $prefix -eq '-'){
            if($cursor -ge $before.Count -or $before[$cursor] -cne $body){throw "Delta context mismatch at old line $($cursor+1)"}
            $cursor++
            $oldUsed++
        }
        if($prefix -eq ' ' -or $prefix -eq '+'){$built.Add($body);$newUsed++}
        if($prefix -ne ' ' -and $prefix -ne '-' -and $prefix -ne '+' -and $prefix -ne '\'){throw 'Invalid delta line'}
        $patchIndex++
    }
    if($oldUsed -ne $oldCount -or $newUsed -ne $newCount){throw 'Delta hunk count mismatch'}
    $hunks++
}
while($cursor -lt $before.Count){$built.Add($before[$cursor]);$cursor++}
if($built.Count -ne $after.Count){throw 'Reconstructed final line count mismatch'}
for($index=0;$index -lt $after.Count;$index++){if($built[$index] -cne $after[$index]){throw "Reconstructed final mismatch at line $($index+1)"}}

$prior=Get-Content -Raw -LiteralPath (Inside 'results/R007_C/READ_LEDGER_002.json') | ConvertFrom-Json
$priorMap=@{}
foreach($entry in $prior.entries){
    if((Hash $entry.path) -ne $entry.sha256){throw "Prior reading changed: $($entry.path)"}
    $priorMap[$entry.path]=$entry
}
$catalog=Get-Content -Raw -LiteralPath (Inside 'input/REFERENCE_CATALOG.json') | ConvertFrom-Json
$catalogMap=@{}
foreach($item in $catalog.files){$catalogMap[$item.file.Replace('\','/')]=$item.sha256.ToLowerInvariant()}
$referencePrefix='data/cb2d/CB2D-R001-20261016.refs/'
$entries=[System.Collections.Generic.List[object]]::new()
function AddRead([string]$path,[string]$scope,[string]$mode,[string]$use){
    $digest=Hash $path
    $expected=$null
    if($path.StartsWith($referencePrefix)){
        $expected=$catalogMap[$path.Substring($referencePrefix.Length)]
        if(-not $expected -or $digest -ne $expected){throw "Catalog mismatch: $path"}
    }
    $entries.Add([ordered]@{path=$path;sha256=$digest;scope=$scope;read_mode=$mode;dependency_use=$use;catalog_sha256=$expected;catalog_match=$(if($expected){$true}else{$null})})
}
AddRead 'AGENTS.md' 'FULL' 'FULL_REREAD_STAGE_003' 'Workspace, memory and proof contract; current user finite review scope prevails.'
AddRead 'input/RUN_CLOCK.json' 'FULL' 'FULL_REREAD_STAGE_003' 'Unique unchanged R007 clock and HARD_END.'
AddRead 'data/cb2d/CB2D-R001-20261016.md' 'FULL' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Original exact target, fixed k,d,p, walls, sources and quantifiers.'
AddRead 'input/TASK.md' 'FULL' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Original R007 target and invariants; stage-003 user steering controls this review.'
AddRead 'input/MATH_START.md' 'FULL' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Source-endpoint starting system and remaining domain distinction.'
AddRead 'input/PROJECT_BINDING.json' 'FULL' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Same original problem and activation.'
AddRead 'input/REFERENCE_CATALOG.json' 'sections: all entries machine-parsed; bearing hash/path entries' 'REPARSE_AND_HASH_CHECK_STAGE_003' 'Locate and bind bearing originals; no proof status imported.'
AddRead ($referencePrefix+'R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md') 'FULL (prior); sections 1-3 and 5 reread this stage' 'VERIFIED_HASH_REUSE_AND_EXACT_CLAUSE_REREAD' 'Full source logs, both phases, physical ii zero, source-face and derivative jumps, smooth one-sided traces.'
AddRead ($referencePrefix+'R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md') 'FULL' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Full E/J/log domain, coordinate deck and fixed-other-coordinate source growth.'
AddRead ($referencePrefix+'R003/results/math/M_MIXED_COLLAR_004.md') 'FULL' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Existing regular same-S fixed-sheet collar only; no re-audit of all C entrance dependencies.'
AddRead 'results/R007_C/READ_LEDGER_002.json' 'sections: active entries and integrity hash bindings; all entries parsed' 'PROVENANCE_READ_STAGE_003' 'C own prior full-read scopes and immutable hashes, not a proof substitute.'
AddRead $finalPath 'FULL' 'HASH_AND_SIZE_VERIFIED_BEFORE_FULL_READ' 'Exact final author theorem and all added proofs; independent review object.'
AddRead 'input/frozen_A002_final/FROZEN_MANIFEST.json' 'FULL' 'FULL_READ_STAGE_003' 'Final packet version/hash scope only; no author acceptance inherited.'
AddRead 'input/A002_author_delta/BINDING.json' 'FULL' 'FULL_READ_STAGE_003' 'Earlier/final version binding; no R1 verdict supplied.'
AddRead 'input/A002_author_delta/DIFF.patch' 'FULL' 'FULL_READ_AND_MECHANICAL_RECONSTRUCTION_STAGE_003' 'Exact final additions; reconstruction checked against complete final file.'
AddRead 'input/earlier_A002_review_object/FROZEN_MANIFEST.json' 'FULL' 'FULL_READ_STAGE_003' 'Earlier R1 object version scope only.'
AddRead $earlierPath 'sections: complete linewise machine comparison via supplied delta; not a separate proof read' 'VERSION_ONLY_HASH_AND_DELTA_RECONSTRUCTION' 'Earlier bytes bind version difference; complete final proof is the reviewed mathematical object.'
AddRead 'input/frozen_A002_final/READ_LEDGER_002.json' 'sections: first 25 lines only' 'METADATA_ONLY_STAGE_003' 'Opening author provenance inspected; not proof evidence or inherited reading/acceptance.'

$packet=Get-Content -Raw -LiteralPath (Inside 'input/frozen_A002_final/FROZEN_MANIFEST.json') | ConvertFrom-Json
$packetMatches=0
foreach($entry in $packet.files){
    if((Hash ('input/frozen_A002_final/'+$entry.path)) -ne $entry.sha256){throw "Frozen packet changed: $($entry.path)"}
    $packetMatches++
}
$reportPath='results/R007_C/SOURCE_THEOREM_FIRST_REPORT_003.md'
$reportHash=Hash $reportPath
if($reportHash -ne '5925d338eba523ad6cf97834d11bb4e2275df3ffc461ee57edc66bcf4792e63a'){throw 'Frozen report changed'}
$sidecar=Get-Content -Raw -LiteralPath (Inside 'results/R007_C/SOURCE_THEOREM_FIRST_REPORT_003.sha256')
if(-not $sidecar.StartsWith($reportHash)){throw 'Report sidecar mismatch'}
$freeze=Get-Content -Raw -LiteralPath (Inside 'results/R007_C/SOURCE_THEOREM_FREEZE_003.json') | ConvertFrom-Json
if($freeze.report.sha256 -ne $reportHash){throw 'Freeze binding mismatch'}
$oldArtifacts=0
foreach($manifestName in @('CHECKSUMS.sha256','CHECKSUMS_002.sha256')){
    foreach($line in (Get-Content -LiteralPath (Inside ('results/R007_C/'+$manifestName)))){
        if(-not $line.Trim()){continue}
        $parts=$line -split '\s+',2
        if((Hash ('results/R007_C/'+$parts[1])) -ne $parts[0]){throw "Earlier C artifact changed: $($parts[1])"}
        $oldArtifacts++
    }
}
$ledger=[ordered]@{
 role='R007_C';stage='003';problem_id='cb2d/CB2D-R001-20261016';RH_MODE='RETHLAS_ONLY';
 review_object_sha256=Hash $finalPath;
 entries=@($entries);
 unchanged_prior_ledger_entries_checked=$prior.entries.Count;
 native_memory_read='Same-problem memory_init and targeted C002 branch-state lookup; no author response or R1 report retrieved.';
 external_theorem_use='NONE. Bounded native theorem retrieval returned no used result; full return saved in SEARCH_LOG_003.json.';
 self_certification='C-authored post-freeze route note excluded from independent audit findings.'
}
$ledger | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $outputRoot 'READ_LEDGER_003.json') -Encoding utf8
$state=Get-Content -Raw -LiteralPath (Inside 'results/R007_C/STATE_DELTA_003.json') | ConvertFrom-Json
if($state.problem_id -ne 'cb2d/CB2D-R001-20261016' -or $state.terminal_verdict -ne 'CHECKPOINT'){throw 'State identity/verdict mismatch'}
$qa=[ordered]@{
 utc=[datetime]::UtcNow.ToString('o');role='R007_C';stage='003';read_entries=$entries.Count;
 catalog_bound_entries=@($entries | Where-Object {$_.catalog_match -eq $true}).Count;
 unchanged_prior_read_entries=$prior.entries.Count;unchanged_prior_C_artifacts=$oldArtifacts;
 frozen_author_packet_matches=$packetMatches;delta_hunks_reconstructed=$hunks;delta_final_line_count=$after.Count;
 final_author_sha256=Hash $finalPath;frozen_report_sha256=$reportHash;
 json_parse='PASS';hash_and_version_checks='PASS';
 mathematical_evidence='Scoped independent source audit only; post-freeze C route proof remains independently unreviewed; no whole-target verifier.'
}
$qa | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $outputRoot 'QA_LOG_003.json') -Encoding utf8
$names=@('SOURCE_THEOREM_FIRST_REPORT_003.md','SOURCE_THEOREM_FIRST_REPORT_003.sha256','SOURCE_THEOREM_FREEZE_003.json','REVIEW_SCOPE_003.md','RESULT_003.md','READ_LEDGER_003.json','STATE_DELTA_003.json','DEPENDENCY_GRAPH_003.mmd','SOURCE_ROUTE_ASSESSMENT_003.md','SEARCH_LOG_003.json','QA_LOG_003.json','finalize_artifacts_003.ps1')
$checksumLines=foreach($name in $names){$digest=Hash ('results/R007_C/'+$name);"$digest  $name"}
$checksumLines | Set-Content -LiteralPath (Join-Path $outputRoot 'CHECKSUMS_003.sha256') -Encoding ascii
$qa | ConvertTo-Json -Depth 6

