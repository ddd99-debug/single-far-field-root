$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outputPath = Join-Path $workspace 'results/R014_R'
$checks = [Collections.Generic.List[object]]::new()

function Get-LocalHash([string]$relativePath) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $workspace $relativePath))
    $prefix = $workspace.TrimEnd('\','/') + [IO.Path]::DirectorySeparatorChar
    if (-not $resolved.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)) {
        throw "Path escaped workspace: $relativePath"
    }
    return (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
}

function Assert-Hash([string]$kind,[string]$relative,[string]$expected) {
    $actual = Get-LocalHash $relative
    $ok = $actual -eq $expected
    $checks.Add([ordered]@{kind=$kind;path=$relative;sha256=$actual;match=$ok})
    if (-not $ok) { throw "Hash mismatch: $relative" }
}

$mainBase = 'input/inbox/MAIN_002/'
$mainManifest = Get-Content -Raw -LiteralPath (Join-Path $workspace ($mainBase+'FROZEN_MANIFEST.json')) | ConvertFrom-Json
foreach ($entry in $mainManifest.files) {
    $relative = $mainBase + $entry.path
    Assert-Hash 'MAIN002_frozen_input' $relative $entry.sha256
    $bytes = (Get-Item -LiteralPath (Join-Path $workspace $relative)).Length
    if ($bytes -ne $entry.bytes) { throw "Input size mismatch: $relative" }
}

$oldManifest = Get-Content -Raw -LiteralPath (Join-Path $workspace 'input/inbox/R_001/FROZEN_MANIFEST.json') | ConvertFrom-Json
foreach ($entry in $oldManifest.files) {
    Assert-Hash 'preserved_own_001' ('results/R014_R/'+$entry.path) $entry.sha256
}

Assert-Hash 'preserved_002_checksum_file' 'results/R014_R/CHECKSUMS_002.sha256' 'ce876ce905d19875a2e73904328df42bec4e5e9fa89a120a212b47798abe8639'
foreach ($line in (Get-Content -LiteralPath (Join-Path $outputPath 'CHECKSUMS_002.sha256'))) {
    $parts = $line -split '\s+',2
    if ($parts.Count -ne 2) { throw 'Invalid old checksum line' }
    Assert-Hash 'preserved_own_002' ('results/R014_R/'+$parts[1]) $parts[0]
}

$expectedInputs = @{
  'input/coordinator/COORDINATOR_TWO_SOURCE_SEPARATOR_007.md'='39a89f96231817027e6625d200d40aad9b145fcf9bb68bb75e35877ff6520ce7'
  'input/coordinator/COORDINATOR_TRANSVERSE_TWO_MONOPOLES_008.md'='699c36a3932cb8adfc53dd9bdc978ae52c8b4300bf6cc2a24bc4beca5320641a'
  'input/inbox/MAIN_002/PERSONAL_CONFLUENCE_002.md'='4e2857f19f3b05409f20d2d48731669541d1d49d526fc471151d0bb1fd30ebdb'
  'input/inbox/C_001/PERSONAL_CONSTRUCTION_001.md'='d000d1b71b036c2209a6a8acaafc826dd04ed9d85946391c09559788e950bf09'
  'data/cb2d/CB2D-R001-20261016.md'='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
}
foreach ($relative in $expectedInputs.Keys) {
    Assert-Hash 'carrying_input_binding' $relative $expectedInputs[$relative]
}

$receipt = Get-Content -Raw -LiteralPath (Join-Path $outputPath 'FIRST_REPORT_BINDING_003.json') | ConvertFrom-Json
Assert-Hash 'first_report_before_repairs' 'results/R014_R/FIRST_REPORT_003.md' $receipt.sha256
foreach ($name in @('STATE_DELTA_003.json','FIRST_REPORT_BINDING_003.json','READ_INDEX_003.json')) {
    $null = Get-Content -Raw -LiteralPath (Join-Path $outputPath $name) | ConvertFrom-Json
}

$clock = Get-Content -Raw -LiteralPath (Join-Path $workspace 'input/RUN_CLOCK.json') | ConvertFrom-Json
$now = [DateTimeOffset]::UtcNow
$deadline = [DateTimeOffset]::Parse($clock.hard_end_utc)
$report = [ordered]@{
    checked_at_utc=$now.ToString('o')
    hard_end_utc=$deadline.ToString('o')
    before_deadline=($now -lt $deadline)
    checks_count=$checks.Count
    all_passed=$true
    all_001_002_preserved=$true
    mathematical_verification=$false
    old_scripts_executed=$false
    checks=$checks
}
$report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $outputPath 'ARTIFACT_CHECKS_003.json') -Encoding utf8
[ordered]@{checks=$checks.Count;all_passed=$true;all_001_002_preserved=$true;before_deadline=($now -lt $deadline)} | ConvertTo-Json
