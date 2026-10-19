$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outputRoot = [IO.Path]::GetFullPath((Join-Path $workspace 'results/R011_R1'))
$utf8 = [Text.UTF8Encoding]::new($false)
function Save-New([string]$Name, [string]$Text) {
    $path = [IO.Path]::GetFullPath((Join-Path $outputRoot $Name))
    if (-not $path.StartsWith($outputRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Output boundary violation.' }
    $stream = [IO.File]::Open($path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
    try { $bytes=$utf8.GetBytes($Text.TrimEnd()+"`n"); $stream.Write($bytes,0,$bytes.Length); $stream.Flush($true) }
    finally { $stream.Dispose() }
}
function Assert-True([bool]$Condition,[string]$Message) { if (-not $Condition) { throw $Message } }
$required = @('FIRST_REPORT_002.md','RECONSTRUCTION_002.md','READ_LEDGER_002.json','REVIEW_SCOPE_002.json','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','REVIEW_WORKLOG_002.md','BUILD_PACKET_002.ps1','raw/HASH_CHECK_002.json','raw/HASH_CHECK_002_CORRECTION.json','raw/PACKET_BUILD_002.json')
foreach ($name in $required) {
    $file=Get-Item -LiteralPath (Join-Path $outputRoot $name)
    Assert-True ($file.Length -gt 0) ('Empty required file: '+$name)
}
$ledger = Get-Content -Raw (Join-Path $outputRoot 'READ_LEDGER_002.json') | ConvertFrom-Json
$scope = Get-Content -Raw (Join-Path $outputRoot 'REVIEW_SCOPE_002.json') | ConvertFrom-Json
$delta = Get-Content -Raw (Join-Path $outputRoot 'STATE_DELTA.json') | ConvertFrom-Json
$build = Get-Content -Raw (Join-Path $outputRoot 'raw/PACKET_BUILD_002.json') | ConvertFrom-Json
$correction = Get-Content -Raw (Join-Path $outputRoot 'raw/HASH_CHECK_002_CORRECTION.json') | ConvertFrom-Json
Assert-True ($ledger.full_content_reads.Count -eq 24 -and $ledger.hash_only_files.Count -eq 14) 'Read-ledger cardinality.'
Assert-True ($correction.reference_entries.Count -eq 13 -and $correction.all_references_match) 'Corrected reference record incomplete.'
$checked = 0
foreach ($entry in @($ledger.full_content_reads)+@($ledger.hash_only_files)) {
    $path=Join-Path $workspace $entry.path
    $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    Assert-True ($hash -eq $entry.sha256 -and (Get-Item -LiteralPath $path).Length -eq $entry.bytes) ('Input changed: '+$entry.path)
    $checked++
}
$manifest=Get-Content -Raw input/frozen/A_001/FROZEN_MANIFEST.json | ConvertFrom-Json
Assert-True ($manifest.files.Count -eq 15) 'Frozen payload count.'
foreach($entry in $manifest.files){
    $path=Join-Path 'input/frozen/A_001' $entry.path
    Assert-True (((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() -eq $entry.sha256) -and ((Get-Item -LiteralPath $path).Length -eq $entry.bytes)) ('Frozen mismatch: '+$entry.path)
}
$firstPath=Join-Path $outputRoot 'FIRST_REPORT_002.md'
$firstHash=(Get-FileHash -LiteralPath $firstPath -Algorithm SHA256).Hash.ToLowerInvariant()
Assert-True ($firstHash -eq $build.first_report_sha256 -and $firstHash -eq $delta.first_report_sha256) 'First report changed after creation.'
Assert-True (([IO.File]::GetAttributes($firstPath) -band [IO.FileAttributes]::ReadOnly) -ne 0) 'First report is not read-only.'
Assert-True ($build.first_report_creation_mode -eq 'FileMode.CreateNew') 'Exclusive creation provenance missing.'
Assert-True ($scope.terminal_verdict -eq 'CHECKPOINT' -and $delta.terminal_verdict -eq 'CHECKPOINT') 'Verdict drift.'
Assert-True (-not $scope.complete_X0_candidate_present -and -not $scope.counts_as_full_X0_reconstruction -and -not $scope.whole_verifier_called) 'Scope overclaim.'
Assert-True ($scope.repairs_required.Count -eq 0 -and $scope.added_mathematical_hypotheses.Count -eq 0) 'Repair/hypothesis metadata drift.'
Assert-True ($scope.first_open_arrow -eq $delta.first_open_arrow) 'Open arrow mismatch.'
Assert-True (([DateTimeOffset]$scope.HARD_END_utc).UtcDateTime -eq ([DateTimeOffset]'2026-10-19T17:25:34Z').UtcDateTime -and ([DateTimeOffset]$scope.T0_utc).UtcDateTime -eq ([DateTimeOffset]'2026-10-19T11:25:34Z').UtcDateTime) 'Clock identity drift.'
Assert-True ([DateTime]::Parse($build.first_report_created_at_utc).ToUniversalTime() -lt [DateTime]::Parse($scope.HARD_END_utc).ToUniversalTime()) 'First report after deadline.'
foreach($name in @('FIRST_REPORT_002.md','RECONSTRUCTION_002.md','RESULT.md','READ_LEDGER_002.json','REVIEW_SCOPE_002.json','STATE_DELTA.json')) {
    $content=Get-Content -Raw (Join-Path $outputRoot $name)
    Assert-True ($content -notmatch '@@[A-Z_]+@@') ('Unexpanded placeholder in '+$name)
}
$result=[ordered]@{
    validated_at_utc=[DateTime]::UtcNow.ToString('o')
    validation_kind='Artifact integrity and scope-consistency checks only; no automated mathematical proof verification.'
    required_artifacts_nonempty=$true
    ledger_input_hashes_rechecked=$checked
    frozen_payloads_rechecked=15
    corrected_reference_records=13
    first_report_exclusive_creation_recorded=$true
    first_report_still_read_only=$true
    first_report_sha256_unchanged=$firstHash
    JSON_and_scope_checks_passed=$true
    inherited_window_unchanged=$true
    checksum_note='CHECKSUMS.sha256 is created after this log and covers every output file except itself. Its entries are then rehashed and compared.'
}
Save-New 'raw/VALIDATION_002.json' ($result | ConvertTo-Json -Depth 6)
$files=@(Get-ChildItem -LiteralPath $outputRoot -File -Recurse | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object FullName)
$rows=@()
foreach($file in $files){
    $relative=$file.FullName.Substring($outputRoot.Length+1).Replace('\','/')
    $hash=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $rows+=($hash+'  '+$relative)
}
Save-New 'CHECKSUMS.sha256' ($rows -join "`n")
$checksumCount=0
foreach($row in Get-Content -LiteralPath (Join-Path $outputRoot 'CHECKSUMS.sha256')){
    $expected=$row.Substring(0,64)
    $relative=$row.Substring(66)
    $actual=(Get-FileHash -LiteralPath (Join-Path $outputRoot $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
    Assert-True ($actual -eq $expected) ('Output checksum mismatch: '+$relative)
    $checksumCount++
}
Assert-True ($checksumCount -eq $files.Count) 'Checksum cardinality mismatch.'
[ordered]@{result='Artifact integrity checks passed';at_utc=[DateTime]::UtcNow.ToString('o');output_files_hashed=$checksumCount;first_report_sha256=$firstHash;first_report_unchanged=$true;terminal_verdict='CHECKPOINT';mathematical_service_verification=$false} | ConvertTo-Json
