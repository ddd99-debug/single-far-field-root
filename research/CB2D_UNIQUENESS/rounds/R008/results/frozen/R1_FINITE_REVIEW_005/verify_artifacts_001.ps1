$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$outdir=Join-Path $workspace 'results/R008_R1'
function Safe-Path([string]$Relative) {
    $resolved=[IO.Path]::GetFullPath((Join-Path $workspace $Relative))
    if (-not $resolved.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
    $resolved
}
function Hash([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
$target='input/frozen_MAIN001/PERSONAL_DERIVATION_001_v2.md'
$expectedTarget='65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe'
if ((Hash (Safe-Path $target)) -ne $expectedTarget) { throw 'Target mismatch' }
$manifest=Get-Content -LiteralPath (Safe-Path 'input/frozen_MAIN001/FROZEN_MANIFEST.json') -Raw | ConvertFrom-Json
foreach ($entry in $manifest.files) {
    $path=Safe-Path ('input/frozen_MAIN001/'+$entry.path)
    if ((Hash $path) -ne $entry.sha256 -or (Get-Item -LiteralPath $path).Length -ne $entry.bytes) { throw "Frozen packet mismatch: $($entry.path)" }
}
$ledger=Get-Content -LiteralPath (Join-Path $outdir 'READ_LEDGER_001.json') -Raw | ConvertFrom-Json
$events=@(Get-Content -LiteralPath (Join-Path $outdir 'READ_EVENTS_001.jsonl') | ForEach-Object { $_ | ConvertFrom-Json })
foreach ($entry in $ledger.files) {
    $path=Safe-Path $entry.path
    if ((Hash $path) -ne $entry.sha256 -or (Get-Item -LiteralPath $path).Length -ne $entry.bytes) { throw "Read source mismatch: $($entry.path)" }
    $lines=[IO.File]::ReadAllLines($path)
    if ($lines.Length -ne $entry.total_lines) { throw "Line count mismatch: $($entry.path)" }
    $coverage=[Collections.Generic.SortedSet[int]]::new()
    foreach ($event in @($events | Where-Object path -eq $entry.path)) {
        if ($event.sha256 -ne $entry.sha256 -or $event.start_line -lt 1 -or $event.end_line -gt $entry.total_lines) { throw 'Event integrity mismatch' }
        for ($line=$event.start_line; $line -le $event.end_line; $line++) { [void]$coverage.Add($line) }
    }
    if ($coverage.Count -ne $entry.covered_lines) { throw 'Coverage mismatch' }
    if ($entry.read_level -eq 'FULL_BODY_READ' -and ($coverage.Count -ne $entry.total_lines -or $coverage.Min -ne 1 -or $coverage.Max -ne $entry.total_lines)) { throw 'False full-read label' }
    $ledgerCoverage=[Collections.Generic.SortedSet[int]]::new()
    foreach ($range in $entry.actual_read_ranges) {
        for ($line=$range[0]; $line -le $range[1]; $line++) { [void]$ledgerCoverage.Add($line) }
    }
    if (-not $coverage.SetEquals($ledgerCoverage)) { throw 'Ledger/event range discrepancy' }
}
$freeze=Get-Content -LiteralPath (Join-Path $outdir 'FIRST_REPORT_FREEZE_001.json') -Raw | ConvertFrom-Json
foreach ($entry in $freeze.files) {
    $path=Safe-Path ('results/R008_R1/'+$entry.path)
    if ((Hash $path) -ne $entry.sha256 -or -not (Get-Item -LiteralPath $path).IsReadOnly) { throw "Frozen report mismatch: $($entry.path)" }
}
$binding=Get-Content -LiteralPath (Join-Path $outdir 'BINDING_001.json') -Raw | ConvertFrom-Json
if ($binding.target_sha256 -ne $expectedTarget -or $binding.verdict -ne 'CHECKPOINT' -or $binding.finding_level -ne 'AUDIT_FINDING_ONLY') { throw 'Scope mismatch' }
if ($binding.first_report_sha256 -ne (Hash (Join-Path $outdir 'FIRST_REPORT_001.md'))) { throw 'Report binding mismatch' }
if ($binding.review_scope_sha256 -ne (Hash (Join-Path $outdir 'REVIEW_SCOPE_001.md'))) { throw 'Scope binding mismatch' }
if ((Hash (Join-Path $outdir 'REPORT_CANDIDATE_003.md')) -ne $binding.first_report_sha256) { throw 'Frozen candidate differs' }
$delta=Get-Content -LiteralPath (Join-Path $outdir 'STATE_DELTA_001.json') -Raw | ConvertFrom-Json
if ($delta.first_report_sha256 -ne $binding.first_report_sha256 -or $delta.canonical_control_edited -or $delta.round_termination_requested) { throw 'State-delta mismatch' }
foreach ($pair in @(@('RESULT_001.md','RESULT.md'),@('STATE_DELTA_001.json','STATE_DELTA.json'))) {
    if ((Test-Path -LiteralPath (Join-Path $outdir $pair[1])) -and (Hash (Join-Path $outdir $pair[0])) -ne (Hash (Join-Path $outdir $pair[1]))) { throw 'Contract filename differs from numbered artifact' }
}
$checksumCount=0
$checksumPath=Join-Path $outdir 'CHECKSUMS.sha256'
if (Test-Path -LiteralPath $checksumPath) {
    foreach ($line in Get-Content -LiteralPath $checksumPath) {
        if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed checksum line' }
        $expected=$Matches[1]; $relative=$Matches[2]
        $path=Safe-Path ('results/R008_R1/'+$relative)
        if ((Hash $path) -ne $expected) { throw "Checksum mismatch: $relative" }
        $checksumCount++
    }
    $artifactCount=@(Get-ChildItem -LiteralPath $outdir -File | Where-Object Name -ne 'CHECKSUMS.sha256').Count
    if ($artifactCount -ne $checksumCount) { throw 'Checksum inventory incomplete' }
}
[ordered]@{
    verification_kind='LOCAL_BYTES_AND_LEDGER_ONLY_NOT_A_MATHEMATICAL_VERIFIER'
    status='PASS';checked_utc=[DateTime]::UtcNow.ToString('o')
    target_sha256=$expectedTarget;frozen_packet_file_count=$manifest.files.Count
    read_source_file_count=$ledger.files.Count;full_body_count=$ledger.full_body_count
    frozen_report_file_count=$freeze.files.Count;first_report_sha256=$binding.first_report_sha256
    checksum_entries_verified=$checksumCount;round_termination_requested=$false
}|ConvertTo-Json -Depth 5
