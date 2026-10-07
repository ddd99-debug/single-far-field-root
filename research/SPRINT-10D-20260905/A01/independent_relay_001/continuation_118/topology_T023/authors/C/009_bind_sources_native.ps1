param([switch]$Inventory)
$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$owned = Join-Path $taskRoot 'results/c018_topology/T023/authors/C'
if (-not (Test-Path -LiteralPath (Join-Path $taskRoot 'BOUNDARY_C118.json'))) { throw 'Wrong workspace' }
function Write-NewOwned([string]$Name,[string]$Body) {
    if ([System.IO.Path]::GetFileName($Name) -ne $Name) { throw 'Output must be a filename' }
    $target = Join-Path $owned $Name
    $bytes = [System.Text.UTF8Encoding]::new($false).GetBytes($Body)
    $stream = [System.IO.File]::Open($target,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)
    try { $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
if ($Inventory) {
    $lines = @(Get-ChildItem -LiteralPath $owned -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name | ForEach-Object {
        (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $_.Name
    })
    Write-NewOwned 'CHECKSUMS.sha256' (($lines -join "`n")+"`n")
    Write-Output ('Owned files bound: '+$lines.Count)
    exit 0
}
$old='inputs/c117/C116/topology_T021/review_packet001/'
$prev='inputs/c118/C117/'
$cur='results/c018_topology/T023/'
$scope=@(
    @('data/c018_topology/T023/refs/USER_TASK.md','FULL current task'),
    @('data/c018_topology/T023/refs/USER_AUTHORIZATION.md','FULL current authorization'),
    @('BOUNDARY_C118.json','FULL current boundary'),
    @('INPUT_MANIFEST_C118.json','PARSED binding; raw display truncated'),
    @(($cur+'ACTUAL_OBJECT_AND_SPACES.md'),'FULL'),
    @(($cur+'owner_trial_scope_001.md'),'FULL author note'),
    @(($cur+'owner_actual_linear_trial_002.md'),'FULL author note'),
    @(($cur+'lead/001_REAL_NORMAL_TRIAL.md'),'FULL author comparison'),
    @(($cur+'lead/003_LINEAR_TRIAL_EXACT_COMPARISON.md'),'FULL author comparison'),
    @(($cur+'authors/B/002_INTERFACE_TO_A_AND_LEAD.md'),'FULL author comparison'),
    @(($cur+'authors/B/003_CURRENT_COLUMNS_SEED_HIGH_TRIAL.md'),'FULL author comparison'),
    @(($cur+'authors/B/004_SOURCE_CORRELATION_AND_COST_COMPARISON.md'),'FULL author comparison'),
    @(($cur+'records/001_BINDING_AND_TRIAL_SCOPE.md'),'FULL administrative report'),
    @(($cur+'records/INPUT_BINDING_CHECK.json'),'PARSED metadata only'),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md','FULL skill'),
    @(($old+'C095_infinite_inverse.tex'),'FULL proof text'),
    @(($old+'C095_central.tex'),'FULL proof text'),
    @(($old+'C095_analytic_foundations.tex'),'PARTIAL: lines1-207,290-1202; full used proofs'),
    @(($old+'C095_certificate.tex'),'FULL specification; no new replay'),
    @(($old+'C105_PROOF.md'),'PARTIAL: lines173-898; full used proofs'),
    @(($old+'A002_COMPLETE_RESPONSE.md'),'FULL reconstruction'),
    @(($old+'C110_CENTER_REPAIR.md'),'FULL proof text'),
    @(($old+'C111_STATEMENT.md'),'FULL statement'),
    @(($old+'C111_PROOF.md'),'PARTIAL: lines162-286; full sections5-10'),
    @(($old+'C112_OFF_ZERO_PDE.md'),'FULL proof text'),
    @('inputs/c108/C107/CORPUS_INDEX_USAGE.md','FULL index rules'),
    @('inputs/c108/C107/REUSE_AND_CORRECTIONS.md','PARTIAL: search hits and lines156-177')
)
foreach ($name in @('RESULT.md','RESUME.md','ROOT_MATHEMATICAL_ADJUDICATION.md')) { $scope += ,@(($prev+$name),'FULL frozen author scope') }
foreach ($name in @('ACTUAL_FAMILY_AND_SOURCE.md','NATURAL_CONTROL_DRIFT.md')) { $scope += ,@(($prev+'topology_T022/'+$name),'FULL frozen author source') }
foreach ($name in @('001_ENDPOINT_COMPARISON_TEST.md','002_COMPLETE_NORM_AND_TRANSPORT_TEST.md','003_DOMAIN_COMPARISON_AND_CURRENT_SELECTION.md','004_NATURAL_NORMALIZED_GEOMETRY_TEST.md','005_ACTUAL_ANCHOR_DUAL_SUBSTITUTION.md','007_SPHERICAL_FORWARD_CONSTANTS.md')) { $scope += ,@(($prev+'topology_T022/lead/'+$name),'FULL frozen author source') }
foreach ($name in @('A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md','A/010_ANCHOR_PAIRING_DOUBLE_COMMUTATOR_AND_DEFECT.md','B/007_ACTUAL_ANCHOR_COMMUTATOR_AND_FEEDBACK_TEST.md')) { $scope += ,@(($prev+'topology_T022/authors/'+$name),'FULL frozen author source') }
$manifestPath = Join-Path $taskRoot 'INPUT_MANIFEST_C118.json'
$manifest = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
$lookup=@{}
foreach ($entry in $manifest.entries) { $lookup[$entry.staged_path.Replace('\','/')]=$entry }
$rows=@()
$mismatches=@()
foreach ($pair in $scope) {
    $rel=[string]$pair[0]
    $path=[System.IO.Path]::GetFullPath((Join-Path $taskRoot $rel))
    if (-not $path.StartsWith($taskRoot+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
    $size=(Get-Item -LiteralPath $path).Length
    $sha=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    $record=[ordered]@{path=$rel;read_scope=[string]$pair[1];bytes=$size;sha256=$sha}
    if ($lookup.ContainsKey($rel)) {
        $entry=$lookup[$rel]
        $match=($size -eq $entry.bytes -and $sha -eq $entry.sha256)
        $record.binding_status=if($match){'MANIFEST_MATCH'}else{'MISMATCH'}
        $record.source_commit=$entry.source_commit
        $record.source_repo_path=$entry.source_repo_path
        $record.expected_sha256=$entry.sha256
        $record.expected_bytes=$entry.bytes
        if(-not $match){$mismatches += $rel}
    } else { $record.binding_status='CURRENT_OR_LOCAL_SNAPSHOT_NOT_MANIFEST_LISTED' }
    $rows += [pscustomobject]$record
}
$receipt=[ordered]@{
    checked_utc=[DateTimeOffset]::UtcNow.ToString('o')
    generator='009_bind_sources_native.ps1; Python attempt failed with exit1 and no output'
    role='C118 bounded AUTHOR C'
    scope='Selected-source bytes only; not mathematical verification'
    manifest_sha256=(Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant()
    selected_count=$rows.Count
    manifest_matched=@($rows | Where-Object binding_status -eq 'MANIFEST_MATCH').Count
    current_or_local_snapshots=@($rows | Where-Object binding_status -like 'CURRENT*').Count
    mismatches=$mismatches
    records=$rows
}
$log=@(
    'BYTE BINDING ONLY — not proof verification',
    ('UTC: '+$receipt.checked_utc),
    ('Selected files: '+$receipt.selected_count),
    ('Manifest matches: '+$receipt.manifest_matched),
    ('Current/local snapshots: '+$receipt.current_or_local_snapshots),
    ('Mismatches: '+$mismatches.Count),
    ('Manifest SHA256: '+$receipt.manifest_sha256),
    'Generator: 009_bind_sources_native.ps1; no service/config changes'
) -join "`n"
Write-NewOwned '007_SOURCE_BINDINGS.json' (($receipt | ConvertTo-Json -Depth 6)+"`n")
Write-NewOwned '008_BINDING_LOG.txt' ($log+"`n")
Write-Output $log
if($mismatches.Count -gt 0){exit 1}
