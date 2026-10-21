param([switch]$CheckManifestOnly)
$ErrorActionPreference = 'Stop'
$stageDir = $PSScriptRoot
$workspaceDir = (Get-Location).Path
$expectedStageDir = Join-Path $workspaceDir 'results/cb2d/CB2D-R001-20261016'
if ((Resolve-Path -LiteralPath $stageDir).Path -ne (Resolve-Path -LiteralPath $expectedStageDir).Path) {
    throw 'Run from the supplied P workspace; stage directory mismatch.'
}
function Get-StageHash([string]$Name) {
    return (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $stageDir $Name)).Hash.ToLowerInvariant()
}
if ($CheckManifestOnly) {
    $count = 0
    foreach ($line in Get-Content -LiteralPath (Join-Path $stageDir 'CHECKSUMS_002.sha256')) {
        if ($line -match '^([a-f0-9]{64})  ([^/\\]+)$') {
            $expected = $Matches[1]
            $name = $Matches[2]
            if ((Get-StageHash $name) -ne $expected) { throw "Stage checksum mismatch: $name" }
            $count++
        } elseif ($line.Trim().Length -gt 0) { throw 'Invalid manifest line' }
    }
    Write-Output "P002 manifest verified: $count files. This is file integrity, not proof verification."
    exit 0
}
$oldChecks = @()
foreach ($line in Get-Content -LiteralPath (Join-Path $stageDir 'CHECKSUMS.sha256')) {
    if ($line -match '^([a-f0-9]{64})  ([^/\\]+)$') {
        $expected = $Matches[1]
        $name = $Matches[2]
        $resolvedName = if ($name -eq 'RESULT.md') { 'ORIGINAL_RESULT_P001_002.md' } else { $name }
        $actual = Get-StageHash $resolvedName
        $oldChecks += [pscustomobject]@{historical_path=$name; current_path=$resolvedName; sha256=$actual; match=($actual -eq $expected)}
    }
}
if (@($oldChecks | Where-Object { -not $_.match }).Count -ne 0) { throw 'P001 preservation mismatch' }
$parsed = @()
foreach ($name in @('STATE_DELTA_002.json','READING_LEDGER_002.json','P001_PRESERVATION_002.json','FREEZE_002.json')) {
    $null = Get-Content -LiteralPath (Join-Path $stageDir $name) -Raw | ConvertFrom-Json
    $parsed += $name
}
$state = Get-Content -LiteralPath (Join-Path $stageDir 'STATE_DELTA_002.json') -Raw | ConvertFrom-Json
if ($state.stage -ne 'P002' -or $state.verdict -ne 'CHECKPOINT' -or $state.clock_reset -ne $false) { throw 'Stage metadata mismatch' }
$clock = Get-Content -LiteralPath (Join-Path $workspaceDir 'input/RUN_CLOCK.json') -Raw | ConvertFrom-Json
if ([datetimeoffset]$state.hard_end_utc -ne [datetimeoffset]$clock.hard_end_utc) { throw 'Deadline mismatch' }
if ((Get-StageHash 'RESULT.md') -ne (Get-StageHash 'RESULT_002.md')) { throw 'Current aggregate mismatch' }
$inboxPath = Join-Path $workspaceDir 'input/inbox/P_SECOND_INPUT/R002_PLANE_GAUGE_COUNTEREXAMPLE.md'
$inboxHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $inboxPath).Hash.ToLowerInvariant()
if ($inboxHash -ne '9aa8f574665a9c5b868ebc22f5fa0ae600c34d53ec68c588d5f6d7a5415568bf') { throw 'Inbox mismatch' }
$record = [ordered]@{
    stage='P002'
    check_type='File integrity and metadata only; not mathematical or independent verification'
    historical_checks=$oldChecks
    original_manifest_sha256=(Get-StageHash 'CHECKSUMS.sha256')
    json_parsed=$parsed
    aggregate_matches_stage_result=$true
    inherited_deadline_matches=$true
    inbox_sha256=$inboxHash
    mathematical_verifier_called=$false
    independent_acceptance=$false
}
$record | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $stageDir 'VALIDATION_002.json') -Encoding utf8
Write-Output 'P001 preservation: 18 entries; P002 JSON, aggregate, deadline, inbox hash: passed.'
