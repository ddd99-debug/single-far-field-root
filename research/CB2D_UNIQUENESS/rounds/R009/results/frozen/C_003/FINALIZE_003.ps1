$ErrorActionPreference = 'Stop'
$c003Root = (Get-Location).Path
$c003Out = Join-Path $c003Root 'results/R009_C'
$c003Now = [DateTime]::UtcNow.ToString('o')

function Local-Path([string]$relative) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $c003Root $relative))
    if (-not $resolved.StartsWith($c003Root + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
    return $resolved
}
function Local-Sha([string]$relative) {
    return (Get-FileHash -LiteralPath (Local-Path $relative) -Algorithm SHA256).Hash.ToLower()
}
function New-Output([string]$name, [string]$text) {
    if ($name -notmatch '_003\.(json|sha256)$') { throw 'Only new numbered output allowed' }
    $path = [IO.Path]::GetFullPath((Join-Path $c003Out $name))
    if (-not $path.StartsWith($c003Out + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside output root' }
    $bytes = [Text.UTF8Encoding]::new($false).GetBytes($text)
    $stream = [IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
    try { $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
function New-Json([string]$name, $value) { New-Output $name ($value | ConvertTo-Json -Depth 30) }

$prior = Get-Content -LiteralPath (Local-Path 'results/R009_C/READ_LEDGER_002.json') -Raw | ConvertFrom-Json
$entries = [Collections.Generic.List[object]]::new()
$priorChecks = [Collections.Generic.List[object]]::new()
$bearingPrior = @(
    'data/cb2d/CB2D-R001-20261016.md',
    'data/cb2d/CB2D-R001-20261016.refs/R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md',
    'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md',
    'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md',
    'data/cb2d/CB2D-R001-20261016.refs/RECOVERY/reviews/final_author_response/SOURCE_ENDPOINT_ERRATUM.md',
    'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md',
    'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md'
)
foreach ($e in $prior.entries) {
    $actual = Local-Sha $e.path
    if ($actual -ne $e.sha256) { throw ('Prior reading hash changed: '+$e.path) }
    $mode = 'SAME_CONTEXT_PRIOR_READING_HASH_REUSE'
    if ($e.path -eq 'data/cb2d/CB2D-R001-20261016.md') { $mode = 'FULL_REREAD_SUBROUND3_AND_PRIOR_HASH_MATCH' }
    $use = 'Historical reading inventory only; not automatically a current proof dependency'
    if ($bearingPrior -contains $e.path) { $use = 'Current exact physical/source/history dependency within the explicitly scoped theorem' }
    if ($e.path -match '^input/(USER_INSTRUCTION|TASK|MATH_AND_SOURCES|PROJECT_BINDING|RUN_CLOCK|MEMORY_CONTINUITY_LIMIT)\.') { $use = 'Task/clock/binding restrictions, full prior read reused unchanged' }
    if ($e.path -match 'MAIN_005|corner_scope|R008/REPORT') { $use = 'Retained status and historical audit scope only' }
    $entries.Add([ordered]@{path=$e.path;sha256=$actual;bytes=(Get-Item -LiteralPath (Local-Path $e.path)).Length;read_mode=$mode;previous_read_mode=$e.read_mode;prior_ledger='results/R009_C/READ_LEDGER_002.json';prior_hash=$e.sha256;exact_hash_match=$true;current_use=$use})
    $priorChecks.Add([ordered]@{path=$e.path;match=$true})
}

$packetChecks = [Collections.Generic.List[object]]::new()
$manifestMap = @{}
foreach ($packet in @('A_002','B_002','MAIN_002')) {
    $rel = 'input/round3/'+$packet+'/FROZEN_MANIFEST.json'
    $manifest = Get-Content -LiteralPath (Local-Path $rel) -Raw | ConvertFrom-Json
    $manifestMap[$packet]=$manifest
    foreach ($f in $manifest.files) {
        $fileRel = 'input/round3/'+$packet+'/'+$f.path
        $actual = Local-Sha $fileRel
        $size = (Get-Item -LiteralPath (Local-Path $fileRel)).Length
        $match = $actual -eq $f.sha256 -and $size -eq $f.bytes
        if (-not $match) { throw ('Frozen packet mismatch: '+$fileRel) }
        $packetChecks.Add([ordered]@{path=$fileRel;sha256=$actual;expected=$f.sha256;bytes=$size;match=$match})
    }
}
$historical = Get-Content -LiteralPath (Local-Path 'input/round3/HISTORICAL_BINDING.json') -Raw | ConvertFrom-Json
$historicalChecks = @($historical | ForEach-Object {
    $actual=Local-Sha $_.path
    $size=(Get-Item -LiteralPath (Local-Path $_.path)).Length
    if ($actual -ne $_.sha256 -or $size -ne $_.bytes) { throw ('Historical binding mismatch: '+$_.path) }
    [ordered]@{path=$_.path;source_ref=$_.source_ref;sha256=$actual;bytes=$size;match=$true}
})

$fresh = @(
    @('input/round3/INTERFACE_CANDIDATE_003.md','NEW_FULL_PROPOSAL_READ','Full unverified candidate; not imported as a theorem'),
    @('input/round3/COORDINATOR_SOURCE_SCREEN_002.md','NEW_FULL_INDEX_READ','Full prior-failure index; not new mathematics'),
    @('input/round3/HISTORICAL_BINDING.json','FULL_METADATA_READ','All four exact historical bindings'),
    @('input/round3/A_002/PERSONAL_DERIVATION_002.md','NEW_FULL_PROOF_READ','Entire A002 body; Cauchy correction, true domain, forcing and explicitly unpaid inverse endpoint'),
    @('input/round3/B_002/PERSONAL_DERIVATION_002.md','NEW_FULL_PROOF_READ','Entire B002 body; actual paths, phase/product/source and cancellation scope; not formal full-chain acceptance'),
    @('input/round3/B_002/PERSONAL_DERIVATION_001.md','NEW_FULL_PROOF_READ','Entire B001 body; actual same-S involution, alpha and return ordering'),
    @('input/round3/historical/MIXED_ACTION_FULL_SOURCE_001.md','NEW_FULL_PROOF_READ','Entire old action/source argument; avoid repeating as new progress'),
    @('input/round3/historical/C_MIXED_ACTION_CHECK_004.md','NEW_FULL_PROOF_READ','Entire exact scoped historical check'),
    @('input/round3/historical/M_CURVED_REFLECTION_DEFECT_003.md','NEW_FULL_PROOF_READ','Entire curvature calculation; nonlocal reflection not prohibited'),
    @('input/round3/historical/M_FAILED_PHYSICAL_JET_TRANSFER_004.md','NEW_FULL_PROOF_READ','Entire characteristic-domain and physical-jet diagnostic'),
    @('input/round3/MAIN_002/ACTUAL_OVAL_COVARIANCE_002.md','NEW_FULL_PROOF_READ','Entire actual fixed-k single-source moment proof and author scope; not treated as source exclusion'),
    @('data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md','NEW_FULL_PROOF_READ_AND_FULL_REREAD','Entire actual normalized-S/full-source log interface; upstream curve-construction ancestors not newly audited'),
    @('data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_ANGULAR_ARRIVALS_001.md','NEW_FULL_PROOF_READ','Entire text; reflection/interface scope used, original mu unchanged'),
    @('data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/INTERFACE_CHECK.md','NEW_FULL_PROOF_READ','Entire original outer-wall analytic/interface proof'),
    @('input/round3/A_002/FROZEN_MANIFEST.json','PARSED_METADATA_AND_HASH_CHECK','All 31 listed files hashed; source path metadata was not followed outside cwd'),
    @('input/round3/B_002/FROZEN_MANIFEST.json','PARSED_METADATA_AND_HASH_CHECK','All 29 listed files hashed; not all proof bodies read'),
    @('input/round3/MAIN_002/FROZEN_MANIFEST.json','PARSED_METADATA_AND_HASH_CHECK','All 29 listed files hashed; only actual-oval proof newly fully read'),
    @('results/R009_C/READ_LEDGER_002.json','PARSED_METADATA_PRIOR_SCOPE_CHECK','All path/hash/mode entries parsed; a displayed raw reread was truncated and is not claimed as a new full-text read'),
    @('results/R009_C/FIRST_REPORT_FREEZE_002.json','FULL_METADATA_REREAD','Frozen first-report hash and prior manifest anchors'),
    @('results/R009_C/FINALIZE_AUDIT_002.ps1','FULL_CODE_READ_NOT_EXECUTED','Read to preserve earlier artifact/checksum semantics; never rerun')
)
foreach ($item in $fresh) {
    $relative=$item[0]
    $sha=Local-Sha $relative
    $expected=$null
    $basis=$null
    if ($relative -match '^input/round3/(A_002|B_002|MAIN_002)/(.+)$' -and $Matches[2] -ne 'FROZEN_MANIFEST.json') {
        $packetName=$Matches[1]; $packetFile=$Matches[2]
        $f=$manifestMap[$packetName].files | Where-Object path -eq $packetFile
        if ($null -ne $f) { $expected=$f.sha256; $basis='input/round3/'+$packetName+'/FROZEN_MANIFEST.json' }
    }
    if ($relative -match '^input/round3/historical/') {
        $f=$historical | Where-Object path -eq $relative
        $expected=$f.sha256; $basis='input/round3/HISTORICAL_BINDING.json'
    }
    if ($null -ne $expected -and $expected -ne $sha) { throw 'Fresh read binding mismatch' }
    $entries.Add([ordered]@{path=$relative;sha256=$sha;bytes=(Get-Item -LiteralPath (Local-Path $relative)).Length;lines=(Get-Content -LiteralPath (Local-Path $relative)).Count;read_mode=$item[1];current_use=$item[2];expected_sha256=$expected;expected_basis=$basis})
}

$oldArtifacts = [Collections.Generic.List[object]]::new()
foreach ($checkFile in @('CHECKSUMS.sha256','CHECKSUMS_002.sha256')) {
    foreach ($line in Get-Content -LiteralPath (Local-Path ('results/R009_C/'+$checkFile))) {
        if ($line -match '^([0-9a-f]{64})\s+(.+)$') {
            $expected=$Matches[1]; $name=$Matches[2]
            $actual=Local-Sha ('results/R009_C/'+$name)
            if ($actual -ne $expected) { throw ('Old artifact changed: '+$name) }
            $oldArtifacts.Add([ordered]@{manifest=$checkFile;path=$name;sha256=$actual;match=$true})
        }
    }
}
$old001Manifest=(Local-Sha 'results/R009_C/CHECKSUMS.sha256') -eq '727e788528ae05b8f2b4baeb5576fc72b41256ea5dbd6afd13f7260fa96de621'
$old002Manifest=(Local-Sha 'results/R009_C/CHECKSUMS_002.sha256') -eq 'b9770558a5aea76e75917ddea86fe5c718130567b5315b990ca09957e295daee'
$frozen=Get-Content -LiteralPath (Local-Path 'results/R009_C/FIRST_REPORT_FREEZE_002.json') -Raw | ConvertFrom-Json
$firstMatch=(Local-Sha 'results/R009_C/FIRST_REPORT_002.md') -eq $frozen.sha256
if (-not $old001Manifest -or -not $old002Manifest -or -not $firstMatch) { throw 'Immutable report or manifests changed' }
$problemMatch=(Local-Sha 'data/cb2d/CB2D-R001-20261016.md') -eq '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
if (-not $problemMatch) { throw 'Original target changed' }
$state=Get-Content -LiteralPath (Local-Path 'results/R009_C/STATE_DELTA_003.json') -Raw | ConvertFrom-Json
if ($state.verdict -ne 'CHECKPOINT' -or $state.level -ne 'D' -or $state.actual_arrival_classes_excluded -ne 0 -or $state.operational.native_memory_calls_this_subround -ne 0) { throw 'State mismatch' }

New-Json 'READ_LEDGER_003.json' ([ordered]@{
    activation_id=$state.activation_id;role='C';subround=3;RH_MODE='RETHLAS_ONLY';created_utc=$c003Now;
    reading_time_note='This timestamp records ledger creation, not the initial reading times';
    prior_same_context_records_hash_checked=$priorChecks.Count;
    new_fully_read_proof_bodies=11;
    proof_display_note='The eleven newly read proof bodies were fully displayed without truncation earlier in this same subround; later large search outputs and a raw prior-ledger display were truncated and count only as selected metadata/snippet rereads.';
    scope='Independent mathematical attack on the third interface; no formal full-chain acceptance of A002/B002/MAIN002 or own C003';
    original_problem_full_reread=$true;
    not_read_as_proof=@('Any round3 RESULT','MAIN_002/PERSONAL_DERIVATION_002.md','All other files merely hashed from frozen manifests','Upstream C138/C139 curve-construction bodies','All historical ancestors outside selected bearing interfaces');
    no_new_external_theorem_import=$true;no_outside_workspace_reads=$true;canonical_promotion=$false;
    entries=@($entries.ToArray())
})
New-Json 'INPUT_HASH_CHECK_003.json' ([ordered]@{
    created_utc=$c003Now;prior_read_checks=@($priorChecks.ToArray());frozen_packet_checks=@($packetChecks.ToArray());historical_checks=$historicalChecks;
    old_artifact_checks=@($oldArtifacts.ToArray());old001_manifest_unchanged=$old001Manifest;old002_manifest_unchanged=$old002Manifest;first_report_unchanged=$firstMatch;original_problem_unchanged=$problemMatch;
    no_live_Git_or_service_check=$true
})
New-Json 'ARTIFACT_QA_003.json' ([ordered]@{
    created_utc=[DateTime]::UtcNow.ToString('o');status='PASS';kind='artifact_integrity_only_not_mathematical_certification';
    prior_read_hashes_checked=$priorChecks.Count;frozen_packet_files_checked=$packetChecks.Count;historical_files_checked=$historicalChecks.Count;
    old_artifacts_checked=$oldArtifacts.Count;old001_manifest_unchanged=$old001Manifest;old002_manifest_unchanged=$old002Manifest;frozen_first_report_unchanged=$firstMatch;
    result_level='D';actual_classes_excluded=0;new_proof_independently_reaudited=$false;
    native_memory_calls=0;models_agents_verifiers_launched=0;Goal_Git_services_permissions_changed=$false;full_target_proof=$false
})
$newFiles=@('PERSONAL_DERIVATION_003.md','RESULT_003.md','STATE_DELTA_003.json','DEPENDENCY_GRAPH_003.mmd','SELF_CHECK_003.md','FINALIZE_003.ps1','READ_LEDGER_003.json','INPUT_HASH_CHECK_003.json','ARTIFACT_QA_003.json')
$lines=@($newFiles | Sort-Object | ForEach-Object { (Local-Sha ('results/R009_C/'+$_))+'  '+$_ })
New-Output 'CHECKSUMS_003.sha256' (($lines -join "`n")+"`n")
[ordered]@{status='PASS';new_hashed_files=$newFiles.Count;new_total_files=$newFiles.Count+1;prior_artifacts_unchanged=$oldArtifacts.Count;frozen_packet_files=$packetChecks.Count;historical_files=$historicalChecks.Count;read_ledger_entries=$entries.Count;finished_utc=[DateTime]::UtcNow.ToString('o')} | ConvertTo-Json
