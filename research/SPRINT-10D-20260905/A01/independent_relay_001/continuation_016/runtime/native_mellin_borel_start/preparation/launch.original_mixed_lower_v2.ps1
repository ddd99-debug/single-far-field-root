[CmdletBinding()]
param([switch]$Start)
$ErrorActionPreference = 'Stop'
if (-not $Start) { throw 'Preparation only. The root must explicitly invoke this new one-shot launcher with -Start; no process has been started.' }

$mLowerWorkspace = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation'
$mLowerId = 'relay001/continuation_016_mixed_lower'
$mLowerLogDir = Join-Path $mLowerWorkspace ('logs/' + $mLowerId)
$mLowerPrepDir = Join-Path $mLowerLogDir 'preparation'
$mLowerConfig = Get-Content -LiteralPath (Join-Path $mLowerPrepDir 'LAUNCH_CONFIG.json') -Raw | ConvertFrom-Json
if ($mLowerConfig.problem_id -ne $mLowerId -or $mLowerConfig.state -ne 'PREPARED_NOT_LAUNCHED') { throw 'Unexpected preparation configuration.' }
function Assert-MLowerHash([string]$LiteralPath, [string]$Expected) {
    $mLowerHash = (Get-FileHash -LiteralPath $LiteralPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($mLowerHash -ne $Expected) { throw ('Prepared file changed: ' + $LiteralPath) }
}
$mLowerInput = Join-Path $mLowerWorkspace $mLowerConfig.input_path
$mLowerRefRoot = Join-Path $mLowerWorkspace $mLowerConfig.reference_dir
Assert-MLowerHash $mLowerInput $mLowerConfig.input_sha256
Assert-MLowerHash (Join-Path $mLowerRefRoot 'REFS_BINDINGS.json') $mLowerConfig.refs_bindings_sha256
Assert-MLowerHash (Join-Path $mLowerRefRoot 'CHECKSUMS.sha256') $mLowerConfig.refs_checksums_sha256
Assert-MLowerHash (Join-Path $mLowerWorkspace 'AGENTS.md') $mLowerConfig.generation_AGENTS_sha256
Assert-MLowerHash $PSCommandPath $mLowerConfig.launcher_sha256
$mLowerBindings = Get-Content -LiteralPath (Join-Path $mLowerRefRoot 'REFS_BINDINGS.json') -Raw | ConvertFrom-Json
foreach ($mLowerFile in $mLowerBindings.selected_complete_original_references) {
    $mLowerStaged = [System.IO.Path]::GetFullPath((Join-Path $mLowerWorkspace $mLowerFile.staged_workspace_path))
    $mLowerAllowed = [System.IO.Path]::GetFullPath($mLowerRefRoot) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $mLowerStaged.StartsWith($mLowerAllowed, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Staged path escapes this matching reference directory.' }
    Assert-MLowerHash $mLowerStaged $mLowerFile.sha256
    if ((Get-Item -LiteralPath $mLowerStaged).Length -ne $mLowerFile.bytes) { throw 'Staged source byte length changed.' }
}
foreach ($mLowerFile in $mLowerBindings.new_task_files) {
    $mLowerStaged = [System.IO.Path]::GetFullPath((Join-Path $mLowerRefRoot $mLowerFile.path))
    $mLowerAllowed = [System.IO.Path]::GetFullPath($mLowerRefRoot) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $mLowerStaged.StartsWith($mLowerAllowed,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Task path escapes matching refs.' }
    Assert-MLowerHash $mLowerStaged $mLowerFile.sha256
    if ((Get-Item -LiteralPath $mLowerStaged).Length -ne $mLowerFile.bytes) { throw 'Task file byte length changed.' }
}
$mLowerExpected = @($mLowerBindings.selected_complete_original_references | ForEach-Object { $_.staged_relative_path }) + @($mLowerBindings.new_task_files | ForEach-Object { $_.path }) + @('REFS_BINDINGS.json','CHECKSUMS.sha256')
$mLowerActual = @(Get-ChildItem -LiteralPath $mLowerRefRoot -Recurse -File | ForEach-Object { [System.IO.Path]::GetRelativePath($mLowerRefRoot,$_.FullName).Replace('\','/') })
if (@(Compare-Object ($mLowerExpected | Sort-Object) ($mLowerActual | Sort-Object)).Count -ne 0) { throw 'Unexpected missing or extra matching reference file.' }
if ((Get-Item -LiteralPath $mLowerInput).Length -ne $mLowerBindings.input_bytes) { throw 'Input byte length changed.' }
if (@(Get-ChildItem -LiteralPath $mLowerLogDir -Force | Where-Object { $_.Name -ne 'preparation' }).Count -ne 0) { throw 'Existing non-preparation log state; refusing duplicate.' }

foreach ($mLowerUnused in @((Join-Path $mLowerWorkspace ('results/' + $mLowerId)), (Join-Path $mLowerWorkspace ('memory/' + $mLowerId)))) {
    if (Test-Path -LiteralPath $mLowerUnused) { throw ('Preserve existing native state; refusing an uncertain or duplicate launch: ' + $mLowerUnused) }
}
$mLowerLog = Join-Path $mLowerLogDir 'native.log'
$mLowerFinal = Join-Path $mLowerLogDir 'final.md'
$mLowerStatus = Join-Path $mLowerLogDir 'run_status.json'
$mLowerLock = Join-Path $mLowerLogDir 'launch.lock'
foreach ($mLowerUnused in @($mLowerLog,$mLowerFinal,$mLowerStatus,$mLowerLock)) {
    if (Test-Path -LiteralPath $mLowerUnused) { throw ('Preserve existing one-shot evidence: ' + $mLowerUnused) }
}
# Atomic lock is created only by an actual authorized launch, never preparation.
$mLowerLockStream = [System.IO.File]::Open($mLowerLock,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write,[System.IO.FileShare]::None)
$mLowerLockStream.Dispose()
$mLowerState = [ordered]@{
    state='running'; problem_id=$mLowerId; model='gpt-6-astra'; effort='ultra'; fresh_session=$true
    effective_backend_identity='UNVERIFIED'; requested_helpers=0; internal_verifier_authorized=$false
    input_sha256=$mLowerConfig.input_sha256; refs_bindings_sha256=$mLowerConfig.refs_bindings_sha256
    started_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    exit_code=$null; finished_at_utc=$null
}
function Save-MLowerState {
    [System.IO.File]::WriteAllText($mLowerStatus, ($mLowerState | ConvertTo-Json -Depth 10), [System.Text.UTF8Encoding]::new($false))
}
Save-MLowerState
Write-Output ($mLowerState | ConvertTo-Json -Depth 10 -Compress)
$mLowerExit = 1
Push-Location -LiteralPath $mLowerWorkspace
try {
    $ErrorActionPreference = 'Continue'
    & 'C:\Users\dell\AppData\Roaming\npm\codex.cmd' exec -C $mLowerWorkspace `
      -m gpt-6-astra -c 'model_reasoning_effort="ultra"' `
      --dangerously-bypass-approvals-and-sandbox -o $mLowerFinal `
      'Use the actual native AGENTS.md and the authoritative complete task data/relay001/continuation_016_mixed_lower.md, problem_id=relay001/continuation_016_mixed_lower, reference_dir=data/relay001/continuation_016_mixed_lower.refs/. Perform the mandatory original-first native-memory and saved-assessment gate before opening any matching reference file. Then follow the complete new LANE_OBJECTIVE and selected proofs. This is one fresh gpt-6-astra/ultra lead: no helper/model delegation and no verifier call. Independently audit the new complete root mixed-error-transfer proof, then attack an actual signed lower for its retained-head approximant, or an equivalent direct full-source positive-type argument. No source or verifier status is a premise. Preserve every actual derivation, adverse test and source binding, and return a complete candidate or substantive checkpoint for the root. No minimum duration or token quota; no inherited acceptance or physical endpoint claim.' `
      2>&1 | Out-File -LiteralPath $mLowerLog -Encoding utf8
    $mLowerExit = $LASTEXITCODE
    if ($null -eq $mLowerExit) { $mLowerExit = 1 }
}
catch {
    $_ | Out-File -LiteralPath $mLowerLog -Append -Encoding utf8
    $mLowerExit = 1
}
finally {
    $mLowerState.state='terminal'
    $mLowerState.exit_code=$mLowerExit
    $mLowerState.finished_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    Save-MLowerState
    Pop-Location
}
Write-Output ($mLowerState | ConvertTo-Json -Depth 10 -Compress)
exit $mLowerExit
