$ErrorActionPreference = 'Stop'
$auditRoot = (Get-Location).Path
$auditOut = Join-Path $auditRoot 'results/R009_C'
$auditNow = [DateTime]::UtcNow.ToString('o')

function Get-LocalPath([string]$relative) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $auditRoot $relative))
    if (-not $resolved.StartsWith($auditRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
    return $resolved
}
function Get-Sha([string]$relative) {
    return (Get-FileHash -LiteralPath (Get-LocalPath $relative) -Algorithm SHA256).Hash.ToLower()
}
function Write-NewJson([string]$name, $value) {
    $target = [IO.Path]::GetFullPath((Join-Path $auditOut $name))
    if (-not $target.StartsWith($auditOut + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside output root' }
    $bytes = [Text.UTF8Encoding]::new($false).GetBytes(($value | ConvertTo-Json -Depth 30))
    $stream = [IO.File]::Open($target, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
    try { $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}

$prior = Get-Content -Raw (Get-LocalPath 'results/R009_C/READ_LEDGER_001.json') | ConvertFrom-Json
$round8 = Get-Content -Raw (Get-LocalPath 'input/R008_EXACT_INPUTS.json') | ConvertFrom-Json
$aManifest = Get-Content -Raw (Get-LocalPath 'input/round2/A_001/FROZEN_MANIFEST.json') | ConvertFrom-Json
$frozen = Get-Content -Raw (Get-LocalPath 'results/R009_C/FIRST_REPORT_FREEZE_002.json') | ConvertFrom-Json
$entries = [Collections.Generic.List[object]]::new()
$reread = @('data/cb2d/CB2D-R001-20261016.md','data/cb2d/CB2D-R001-20261016.refs/R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md','input/RUN_CLOCK.json','input/MEMORY_CONTINUITY_LIMIT.md','input/PROJECT_BINDING.json')

foreach ($e in @($prior.entries | Where-Object read_mode -eq 'NEW_FULL')) {
    $sha = Get-Sha $e.path
    if ($sha -ne $e.sha256) { throw ('Prior full-read hash changed: ' + $e.path) }
    $mode = 'SAME_CONTEXT_SUBROUND1_FULL_READ_HASH_REUSE'
    if ($reread -contains $e.path) { $mode = 'FULL_REREAD_SUBROUND2_AND_PRIOR_HASH_MATCH' }
    $use = 'Historical complete-reading inventory; not automatically a current proof dependency'
    if ($e.path -match '^input/') { $use = 'Binding and original task restrictions; TASK also reread at lines 100-112' }
    if ($e.path -match 'CB2D-R001-20261016\.md$|ROOT_FULL_SOURCE_RADIATION') { $use = 'Current physical/source/optical normalization dependency' }
    if ($e.path -match 'MAIN_005|corner_scope') { $use = 'Historical scope only; no new audit of all antecedents' }
    $entries.Add([ordered]@{path=$e.path;sha256=$sha;bytes=(Get-Item -LiteralPath (Get-LocalPath $e.path)).Length;read_mode=$mode;prior_ledger='results/R009_C/READ_LEDGER_001.json';prior_hash=$e.sha256;exact_hash_match=$true;use=$use})
}

$fresh = @(
    @('input/round2/A_001/PERSONAL_DERIVATION_001.md','NEW_FULL_PROOF_READ','Sole targeted audited author body; all 385 lines'),
    @('data/cb2d/CB2D-R001-20261016.refs/R008/results/frozen/MAIN_003/PERSONAL_DERIVATION_003.md','NEW_FULL_PROOF_READ','All 397 lines read; sections 4 and 7 are load bearing; finite-base chain not reaudited'),
    @('data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md','NEW_FULL_PROOF_READ','All 327 lines; complete branches, fixed source endpoints and actual integer convention'),
    @('data/cb2d/CB2D-R001-20261016.refs/RECOVERY/reviews/final_author_response/SOURCE_ENDPOINT_ERRATUM.md','NEW_FULL_PROOF_READ','All 160 lines; fixed endpoint and source reference compatibility reconstructed'),
    @('data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md','NEW_FULL_PROOF_READ','All 134 lines; complete E/Ec/J/log and physical initial branch'),
    @('data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md','NEW_FULL_PROOF_READ','All 500 lines; actual collar/history interface only, not new full-chain acceptance'),
    @('data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md','NEW_FULL_PROOF_READ','All 390 lines; accurate historical first-report scope, not blanket inherited acceptance'),
    @('input/round2/A_001/FROZEN_MANIFEST.json','FULL_METADATA_READ','A001 frozen manifest; all 17 entries checked'),
    @('input/round2/COORDINATOR_SOURCE_SCREEN_001.md','FULL_INDEX_TEXT_READ','Old failure index only; no new mathematical conclusion imported'),
    @('input/round2/A_001/DEPENDENCY_GRAPH.mmd','FULL_METADATA_READ','Dependency orientation; not proof authority'),
    @('input/round2/A_001/SELF_CHECK_001.md','FULL_TEXT_READ','Author self-check read after own proof reading; not independent evidence'),
    @('input/round2/A_001/READ_LEDGER_001.json','SELECTED_METADATA_ONLY','Selected source records and top-level names; not claimed full ledger read'),
    @('results/R009_C/READ_LEDGER_001.json','FULL_METADATA_REREAD','Own prior full-read evidence and immutable hashes'),
    @('input/R008_EXACT_INPUTS.json','PARSED_BINDING_INDEX_ONLY','Metadata and actually used matching entries; not full reading of all listed proof bodies')
)
foreach ($item in $fresh) {
    $relative = $item[0]
    $sha = Get-Sha $relative
    $expected = $null
    $basis = $null
    if ($relative -eq 'input/round2/A_001/PERSONAL_DERIVATION_001.md') {
        $expected = ($aManifest.files | Where-Object path -eq 'PERSONAL_DERIVATION_001.md').sha256
        $basis = 'input/round2/A_001/FROZEN_MANIFEST.json'
    }
    $prefix = 'data/cb2d/CB2D-R001-20261016.refs/'
    if ($relative.StartsWith($prefix+'R008/')) {
        $key = $relative.Substring($prefix.Length)
        $binding = $round8.files | Where-Object path -eq $key
        if ($null -ne $binding) { $expected=$binding.sha256; $basis='input/R008_EXACT_INPUTS.json' }
    }
    if ($null -ne $expected -and $sha -ne $expected) { throw ('Binding mismatch: '+$relative) }
    $entries.Add([ordered]@{path=$relative;sha256=$sha;bytes=(Get-Item -LiteralPath (Get-LocalPath $relative)).Length;lines=(Get-Content -LiteralPath (Get-LocalPath $relative)).Count;read_mode=$item[1];use=$item[2];expected_sha256=$expected;expected_basis=$basis;binding_match= $(if ($null -eq $expected) {$null} else {$true})})
}

$aChecks = @($aManifest.files | ForEach-Object {
    $relative = 'input/round2/A_001/' + $_.path
    [ordered]@{path=$relative;sha256=(Get-Sha $relative);hash_match=((Get-Sha $relative) -eq $_.sha256);bytes_match=((Get-Item -LiteralPath (Get-LocalPath $relative)).Length -eq $_.bytes)}
})
foreach ($c in $aChecks) { if (-not $c.hash_match -or -not $c.bytes_match) { throw 'A frozen packet mismatch' } }

$oldChecks = @()
foreach ($line in (Get-Content -LiteralPath (Get-LocalPath 'results/R009_C/CHECKSUMS.sha256'))) {
    if ($line -match '^([0-9a-f]{64})\s+(.+)$') {
        $expected = $Matches[1]; $name = $Matches[2]
        $actual = Get-Sha ('results/R009_C/'+$name)
        $oldChecks += [ordered]@{path=$name;expected=$expected;actual=$actual;match=($actual -eq $expected)}
        if ($actual -ne $expected) { throw ('Old artifact changed: '+$name) }
    }
}
$oldManifestMatch = (Get-Sha 'results/R009_C/CHECKSUMS.sha256') -eq $frozen.original_001_checksum_file_sha256
$firstReportMatch = (Get-Sha 'results/R009_C/FIRST_REPORT_002.md') -eq $frozen.sha256
if (-not $oldManifestMatch -or -not $firstReportMatch) { throw 'Immutable manifest/report changed' }

Write-NewJson 'READ_LEDGER_002.json' ([ordered]@{
    activation_id='CB2D-R009-20261019T044601Z-54288054';role='C';subround=2;RH_MODE='RETHLAS_ONLY';created_utc=$auditNow;
    reading_time_note='Hash/ledger time is not represented as initial reading time';
    prior_same_context_full_read_hash_checks=25;fresh_historical_and_author_proof_bodies=7;
    proof_display_truncation='No truncation of the seven newly read proof bodies; author ledger intentionally selected only';
    native_return_display='Tool echoed a large record and display was truncated; full returned object retained directly and saved, status parsed from complete stored return';
    scope='Targeted A001 annular source/cut/forcing audit only; no full M/N2/X2 audit';
    not_read_this_subround=@('input/round2/MAIN_001 proof bodies','input/round2/B_001 proof bodies','A001 RESULT as a proof source','All nineteen R005 C antecedents','All ancestors of R008 finite-base theorem');
    no_outside_workspace_reads=$true;canonical_promotion=$false;entries=@($entries.ToArray())
})
Write-NewJson 'INPUT_HASH_CHECK_002.json' ([ordered]@{created_utc=$auditNow;A001_file_count=$aChecks.Count;A001_checks=$aChecks;old_001_checks=$oldChecks;old_manifest_unchanged=$oldManifestMatch;first_report_unchanged=$firstReportMatch;original_problem_unchanged=((Get-Sha 'data/cb2d/CB2D-R001-20261016.md') -eq '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876');no_live_git_check=$true})

$native = Get-Content -Raw (Get-LocalPath 'results/R009_C/AUDIT_NATIVE_RETURN_002.json') | ConvertFrom-Json
$nativeData = $native.structuredContent
if ($null -eq $nativeData) { $nativeData=($native.content | Where-Object type -eq 'text' | Select-Object -First 1).text | ConvertFrom-Json }
$nativeMatches = [ordered]@{
    first_report=($nativeData.entry.record.full_texts.first_report -ceq (Get-Content -Raw (Get-LocalPath 'results/R009_C/FIRST_REPORT_002.md')));
    scope_note=($nativeData.entry.record.full_texts.scope_note -ceq (Get-Content -Raw (Get-LocalPath 'results/R009_C/FIRST_REPORT_SCOPE_NOTE_002.md')));
    reconstruction=($nativeData.entry.record.full_texts.reconstruction -ceq (Get-Content -Raw (Get-LocalPath 'results/R009_C/PERSONAL_DERIVATION_002.md')))
}
if ($nativeData.status -ne 'ok' -or -not $nativeMatches.first_report -or -not $nativeMatches.scope_note -or -not $nativeMatches.reconstruction) { throw 'Native record/result mismatch' }
$state = Get-Content -Raw (Get-LocalPath 'results/R009_C/STATE_DELTA_002.json') | ConvertFrom-Json
if ($state.level -ne 'D' -or $state.actual_arrival_classes_excluded -ne 0 -or $state.verdict -ne 'CHECKPOINT') { throw 'Status mismatch' }

Write-NewJson 'ARTIFACT_QA_002.json' ([ordered]@{created_utc=[DateTime]::UtcNow.ToString('o');status='PASS';kind='artifact_integrity_only_not_mathematical_certification';prior_001_artifacts_checked=$oldChecks.Count;old_manifest_unchanged=$oldManifestMatch;first_report_hash_unchanged=$firstReportMatch;A001_frozen_files_checked=$aChecks.Count;native_status=$nativeData.status;native_record_timestamp=$nativeData.entry.timestamp_utc;native_full_text_matches=$nativeMatches;all_statuses_D_and_no_excluded_class=$true;models_agents_verifiers_launched=0;services_Goal_Git_permissions_changed=$false;full_target_proof=$false})

$newFiles=@('FIRST_REPORT_002.md','FIRST_REPORT_FREEZE_002.json','FIRST_REPORT_SCOPE_NOTE_002.md','PERSONAL_DERIVATION_002.md','RESULT_002.md','STATE_DELTA_002.json','DEPENDENCY_GRAPH_002.mmd','AUDIT_NATIVE_RETURN_002.json','FINALIZE_AUDIT_002.ps1','READ_LEDGER_002.json','INPUT_HASH_CHECK_002.json','ARTIFACT_QA_002.json')
$checksumLines=@($newFiles | Sort-Object | ForEach-Object { (Get-Sha ('results/R009_C/'+$_))+'  '+$_ })
$checksumTarget=Join-Path $auditOut 'CHECKSUMS_002.sha256'
$checksumBytes=[Text.UTF8Encoding]::new($false).GetBytes(($checksumLines -join "`n")+"`n")
$stream=[IO.File]::Open($checksumTarget,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try { $stream.Write($checksumBytes,0,$checksumBytes.Length) } finally { $stream.Dispose() }
[pscustomobject]@{status='PASS';new_hashed_files=$newFiles.Count;new_total_files=$newFiles.Count+1;old_artifacts_unchanged=$oldChecks.Count;first_report_sha256=$frozen.sha256;native_status=$nativeData.status;read_ledger_entries=$entries.Count;finished_utc=[DateTime]::UtcNow.ToString('o')} | ConvertTo-Json
