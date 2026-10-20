$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outputPath = Join-Path $workspace 'results/R014_R'
$outputResolved = [IO.Path]::GetFullPath($outputPath)
$expectedOutput = [IO.Path]::GetFullPath((Join-Path $workspace 'results/R014_R'))
if ($outputResolved -ne $expectedOutput) { throw 'Unexpected output directory' }

function Get-LocalHash([string]$relativePath) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $workspace $relativePath))
    $prefix = $workspace.TrimEnd('\','/') + [IO.Path]::DirectorySeparatorChar
    if (-not $resolved.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)) {
        throw "Path escaped workspace: $relativePath"
    }
    return (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
}

$checks = [Collections.Generic.List[object]]::new()
foreach ($role in @('P_001','C_001','MAIN_001','R_001')) {
    $base = 'input/inbox/' + $role + '/'
    $manifest = Get-Content -Raw -LiteralPath (Join-Path $workspace ($base+'FROZEN_MANIFEST.json')) | ConvertFrom-Json
    foreach ($entry in $manifest.files) {
        $relative = $base + $entry.path
        $actual = Get-LocalHash $relative
        $bytes = (Get-Item -LiteralPath (Join-Path $workspace $relative)).Length
        $ok = ($actual -eq $entry.sha256) -and ($bytes -eq $entry.bytes)
        $checks.Add([ordered]@{kind='frozen_input';path=$relative;sha256=$actual;bytes=$bytes;match=$ok})
        if (-not $ok) { throw "Frozen input mismatch: $relative" }
        if ($role -eq 'R_001') {
            $ownRelative = 'results/R014_R/' + $entry.path
            if (Test-Path -LiteralPath (Join-Path $workspace $ownRelative)) {
                $ownHash = Get-LocalHash $ownRelative
                $ownOK = $ownHash -eq $entry.sha256
                $checks.Add([ordered]@{kind='preserved_own_001';path=$ownRelative;sha256=$ownHash;match=$ownOK})
                if (-not $ownOK) { throw "Own 001 changed: $ownRelative" }
            }
        }
    }
}

$historical = @{
  'input/targeted_history/R006_C002_PHASE_ENERGY.md'='7f4c040bb3b528bf6e9fdde3a632417634704e4eded48ce38ad30a3c4b0b71a5'
  'input/targeted_history/RECOVERY_C002_REVIEW_EXCERPT.md'='ad22bebc9ec72fa03f4cb6dbbe86adaa40badc9530d767ac86e233587cc1dad3'
  'input/coordinator/COORDINATOR_OFF_ROOT_JOINT_INTERFACE_004.md'='0966336863abbf1e61bb9ab878c8207c8d6d97107747acd25b2b80b523905420'
  'data/cb2d/CB2D-R001-20261016.md'='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
}
foreach ($relative in $historical.Keys) {
    $actual = Get-LocalHash $relative
    $ok = $actual -eq $historical[$relative]
    $checks.Add([ordered]@{kind='targeted_binding';path=$relative;sha256=$actual;match=$ok})
    if (-not $ok) { throw "Targeted source mismatch: $relative" }
}

$receipt = Get-Content -Raw -LiteralPath (Join-Path $outputPath 'FIRST_REPORT_BINDING_002.json') | ConvertFrom-Json
$firstHash = Get-LocalHash 'results/R014_R/FIRST_REPORT_002.md'
if ($firstHash -ne $receipt.sha256) { throw 'First report changed after freeze' }
$checks.Add([ordered]@{kind='pre_repair_report';path='results/R014_R/FIRST_REPORT_002.md';sha256=$firstHash;match=$true})

foreach ($name in @('STATE_DELTA_002.json','FIRST_REPORT_BINDING_002.json','READ_INDEX_002.json')) {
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
    mathematical_verification=$false
    checks=$checks
}
$report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $outputPath 'ARTIFACT_CHECKS_002.json') -Encoding utf8
[ordered]@{checks=$checks.Count;all_passed=$true;before_deadline=($now -lt $deadline);first_report_sha256=$firstHash} | ConvertTo-Json
