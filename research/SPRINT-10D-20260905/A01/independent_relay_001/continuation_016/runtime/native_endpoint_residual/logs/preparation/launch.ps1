[CmdletBinding()]
param([switch]$Start)
$ErrorActionPreference = 'Stop'
if (-not $Start) { throw 'Preparation only. The root must explicitly invoke this new one-shot launcher with -Start; no process has been started.' }

$eResidualWorkspace = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation'
$eResidualId = 'relay001/continuation_016_endpoint_residual'
$eResidualLogDir = Join-Path $eResidualWorkspace ('logs/' + $eResidualId)
$eResidualPrepDir = Join-Path $eResidualLogDir 'preparation'
$eResidualConfig = Get-Content -LiteralPath (Join-Path $eResidualPrepDir 'LAUNCH_CONFIG.json') -Raw | ConvertFrom-Json
if ($eResidualConfig.problem_id -ne $eResidualId -or $eResidualConfig.state -ne 'PREPARED_NOT_LAUNCHED') { throw 'Unexpected preparation configuration.' }
function Assert-EResidualHash([string]$LiteralPath, [string]$Expected) {
    $eResidualHash = (Get-FileHash -LiteralPath $LiteralPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($eResidualHash -ne $Expected) { throw ('Prepared file changed: ' + $LiteralPath) }
}
$eResidualInput = Join-Path $eResidualWorkspace $eResidualConfig.input_path
$eResidualRefRoot = Join-Path $eResidualWorkspace $eResidualConfig.reference_dir
Assert-EResidualHash $eResidualInput $eResidualConfig.input_sha256
Assert-EResidualHash (Join-Path $eResidualRefRoot 'REFS_BINDINGS.json') $eResidualConfig.refs_bindings_sha256
Assert-EResidualHash (Join-Path $eResidualRefRoot 'CHECKSUMS.sha256') $eResidualConfig.refs_checksums_sha256
Assert-EResidualHash (Join-Path $eResidualWorkspace 'AGENTS.md') $eResidualConfig.generation_AGENTS_sha256
Assert-EResidualHash $PSCommandPath $eResidualConfig.launcher_sha256
$eResidualBindings = Get-Content -LiteralPath (Join-Path $eResidualRefRoot 'REFS_BINDINGS.json') -Raw | ConvertFrom-Json
foreach ($eResidualFile in $eResidualBindings.selected_complete_original_references) {
    $eResidualStaged = [System.IO.Path]::GetFullPath((Join-Path $eResidualWorkspace $eResidualFile.staged_workspace_path))
    $eResidualAllowed = [System.IO.Path]::GetFullPath($eResidualRefRoot) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $eResidualStaged.StartsWith($eResidualAllowed, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Staged path escapes this matching reference directory.' }
    Assert-EResidualHash $eResidualStaged $eResidualFile.sha256
    if ((Get-Item -LiteralPath $eResidualStaged).Length -ne $eResidualFile.bytes) { throw 'Staged source byte length changed.' }
}
foreach ($eResidualFile in $eResidualBindings.new_task_files) {
    $eResidualStaged = [System.IO.Path]::GetFullPath((Join-Path $eResidualRefRoot $eResidualFile.path))
    $eResidualAllowed = [System.IO.Path]::GetFullPath($eResidualRefRoot) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $eResidualStaged.StartsWith($eResidualAllowed,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Task path escapes matching refs.' }
    Assert-EResidualHash $eResidualStaged $eResidualFile.sha256
    if ((Get-Item -LiteralPath $eResidualStaged).Length -ne $eResidualFile.bytes) { throw 'Task file byte length changed.' }
}
$eResidualExpected = @($eResidualBindings.selected_complete_original_references | ForEach-Object { $_.staged_relative_path }) + @($eResidualBindings.new_task_files | ForEach-Object { $_.path }) + @('REFS_BINDINGS.json','CHECKSUMS.sha256')
$eResidualActual = @(Get-ChildItem -LiteralPath $eResidualRefRoot -Recurse -File | ForEach-Object { [System.IO.Path]::GetRelativePath($eResidualRefRoot,$_.FullName).Replace('\','/') })
if (@(Compare-Object ($eResidualExpected | Sort-Object) ($eResidualActual | Sort-Object)).Count -ne 0) { throw 'Unexpected missing or extra matching reference file.' }
if ((Get-Item -LiteralPath $eResidualInput).Length -ne $eResidualBindings.input_bytes) { throw 'Input byte length changed.' }
if (@(Get-ChildItem -LiteralPath $eResidualLogDir -Force | Where-Object { $_.Name -ne 'preparation' }).Count -ne 0) { throw 'Existing non-preparation log state; refusing duplicate.' }

foreach ($eResidualUnused in @((Join-Path $eResidualWorkspace ('results/' + $eResidualId)), (Join-Path $eResidualWorkspace ('memory/' + $eResidualId)))) {
    if (Test-Path -LiteralPath $eResidualUnused) { throw ('Preserve existing native state; refusing an uncertain or duplicate launch: ' + $eResidualUnused) }
}
$eResidualLog = Join-Path $eResidualLogDir 'native.log'
$eResidualFinal = Join-Path $eResidualLogDir 'final.md'
$eResidualStatus = Join-Path $eResidualLogDir 'run_status.json'
$eResidualLock = Join-Path $eResidualLogDir 'launch.lock'
foreach ($eResidualUnused in @($eResidualLog,$eResidualFinal,$eResidualStatus,$eResidualLock)) {
    if (Test-Path -LiteralPath $eResidualUnused) { throw ('Preserve existing one-shot evidence: ' + $eResidualUnused) }
}
# Atomic lock is created only by an actual authorized launch, never preparation.
$eResidualLockStream = [System.IO.File]::Open($eResidualLock,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write,[System.IO.FileShare]::None)
$eResidualLockStream.Dispose()
$eResidualState = [ordered]@{
    state='running'; problem_id=$eResidualId; model='gpt-6-astra'; effort='ultra'; fresh_session=$true
    effective_backend_identity='UNVERIFIED'; requested_helpers=0; internal_verifier_authorized=$false
    input_sha256=$eResidualConfig.input_sha256; refs_bindings_sha256=$eResidualConfig.refs_bindings_sha256
    started_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    exit_code=$null; finished_at_utc=$null
}
function Save-EResidualState {
    [System.IO.File]::WriteAllText($eResidualStatus, ($eResidualState | ConvertTo-Json -Depth 10), [System.Text.UTF8Encoding]::new($false))
}
Save-EResidualState
Write-Output ($eResidualState | ConvertTo-Json -Depth 10 -Compress)
$eResidualExit = 1
Push-Location -LiteralPath $eResidualWorkspace
try {
    $ErrorActionPreference = 'Continue'
    & 'C:\Users\dell\AppData\Roaming\npm\codex.cmd' exec -C $eResidualWorkspace `
      -m gpt-6-astra -c 'model_reasoning_effort="ultra"' `
      --dangerously-bypass-approvals-and-sandbox -o $eResidualFinal `
      'Use the actual native AGENTS.md and the authoritative complete task data/relay001/continuation_016_endpoint_residual.md, problem_id=relay001/continuation_016_endpoint_residual, reference_dir=data/relay001/continuation_016_endpoint_residual.refs/. Perform the mandatory original-first native-memory and saved-assessment gate before opening any matching reference file. Then follow the complete new LANE_OBJECTIVE and selected proofs. This is one fresh gpt-6-astra/ultra lead: no helper/model delegation and no verifier call. After the saved original-first gate, independently audit the new complete forced-amplitude/exact-residual proof and the new complete spectral endpoint/interface theorem with their full load-bearing sources. Make a substantive attempt to control the COMPLETE actual residual and establish signed-source noncancellation, or obtain an exact contrary result and change method toward the original physical alternatives. Do not repeat the predecessor checkpoint. Complete relative estimates or full angular/Mellin closure are concrete options, not mandatory routes. The leading model alone is not the source. Mathematical method is autonomous; do not replace the forced value by a generic free-head response. No source or verifier status is a premise. Preserve every actual derivation, adverse test and source binding, and return a complete candidate or substantive checkpoint for the root. No minimum duration or token quota; no inherited acceptance or physical endpoint claim.' `
      2>&1 | Out-File -LiteralPath $eResidualLog -Encoding utf8
    $eResidualExit = $LASTEXITCODE
    if ($null -eq $eResidualExit) { $eResidualExit = 1 }
}
catch {
    $_ | Out-File -LiteralPath $eResidualLog -Append -Encoding utf8
    $eResidualExit = 1
}
finally {
    $eResidualState.state='terminal'
    $eResidualState.exit_code=$eResidualExit
    $eResidualState.finished_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    Save-EResidualState
    Pop-Location
}
Write-Output ($eResidualState | ConvertTo-Json -Depth 10 -Compress)
exit $eResidualExit
