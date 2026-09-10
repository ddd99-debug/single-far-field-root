[CmdletBinding()]
param([switch]$Start)
$ErrorActionPreference = 'Stop'
if (-not $Start) { throw 'Preparation only. The root must explicitly invoke this new one-shot launcher with -Start; no process has been started.' }

$cOrderWorkspace = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation'
$cOrderId = 'relay001/continuation_016_complex_order'
$cOrderLogDir = Join-Path $cOrderWorkspace ('logs/' + $cOrderId)
$cOrderPrepDir = Join-Path $cOrderLogDir 'preparation'
$cOrderConfig = Get-Content -LiteralPath (Join-Path $cOrderPrepDir 'LAUNCH_CONFIG.json') -Raw | ConvertFrom-Json
if ($cOrderConfig.problem_id -ne $cOrderId -or $cOrderConfig.state -ne 'PREPARED_NOT_LAUNCHED') { throw 'Unexpected preparation configuration.' }
function Assert-COrderHash([string]$LiteralPath, [string]$Expected) {
    $cOrderHash = (Get-FileHash -LiteralPath $LiteralPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($cOrderHash -ne $Expected) { throw ('Prepared file changed: ' + $LiteralPath) }
}
$cOrderInput = Join-Path $cOrderWorkspace $cOrderConfig.input_path
$cOrderRefRoot = Join-Path $cOrderWorkspace $cOrderConfig.reference_dir
Assert-COrderHash $cOrderInput $cOrderConfig.input_sha256
Assert-COrderHash (Join-Path $cOrderRefRoot 'REFS_BINDINGS.json') $cOrderConfig.refs_bindings_sha256
Assert-COrderHash (Join-Path $cOrderRefRoot 'CHECKSUMS.sha256') $cOrderConfig.refs_checksums_sha256
Assert-COrderHash (Join-Path $cOrderWorkspace 'AGENTS.md') $cOrderConfig.generation_AGENTS_sha256
$cOrderBindings = Get-Content -LiteralPath (Join-Path $cOrderRefRoot 'REFS_BINDINGS.json') -Raw | ConvertFrom-Json
foreach ($cOrderFile in $cOrderBindings.selected_complete_original_references) {
    $cOrderStaged = [System.IO.Path]::GetFullPath((Join-Path $cOrderWorkspace $cOrderFile.staged_workspace_path))
    $cOrderAllowed = [System.IO.Path]::GetFullPath($cOrderRefRoot) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $cOrderStaged.StartsWith($cOrderAllowed, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Staged path escapes this matching reference directory.' }
    Assert-COrderHash $cOrderStaged $cOrderFile.sha256
}
foreach ($cOrderFile in $cOrderBindings.new_task_files) { Assert-COrderHash (Join-Path $cOrderRefRoot $cOrderFile.path) $cOrderFile.sha256 }
foreach ($cOrderUnused in @((Join-Path $cOrderWorkspace ('results/' + $cOrderId)), (Join-Path $cOrderWorkspace ('memory/' + $cOrderId)))) {
    if (Test-Path -LiteralPath $cOrderUnused) { throw ('Preserve existing native state; refusing an uncertain or duplicate launch: ' + $cOrderUnused) }
}
$cOrderLog = Join-Path $cOrderLogDir 'native.log'
$cOrderFinal = Join-Path $cOrderLogDir 'final.md'
$cOrderStatus = Join-Path $cOrderLogDir 'run_status.json'
$cOrderLock = Join-Path $cOrderLogDir 'launch.lock'
foreach ($cOrderUnused in @($cOrderLog,$cOrderFinal,$cOrderStatus,$cOrderLock)) {
    if (Test-Path -LiteralPath $cOrderUnused) { throw ('Preserve existing one-shot evidence: ' + $cOrderUnused) }
}
# Atomic lock is created only by an actual authorized launch, never preparation.
$cOrderLockStream = [System.IO.File]::Open($cOrderLock,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write,[System.IO.FileShare]::None)
$cOrderLockStream.Dispose()
$cOrderState = [ordered]@{
    state='running'; problem_id=$cOrderId; model='gpt-6-astra'; effort='ultra'; fresh_session=$true
    effective_backend_identity='UNVERIFIED'; requested_helpers=0; internal_verifier_authorized=$false
    input_sha256=$cOrderConfig.input_sha256; refs_bindings_sha256=$cOrderConfig.refs_bindings_sha256
    started_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    exit_code=$null; finished_at_utc=$null
}
function Save-COrderState {
    [System.IO.File]::WriteAllText($cOrderStatus, ($cOrderState | ConvertTo-Json -Depth 10), [System.Text.UTF8Encoding]::new($false))
}
Save-COrderState
Write-Output ($cOrderState | ConvertTo-Json -Depth 10 -Compress)
$cOrderExit = 1
Push-Location -LiteralPath $cOrderWorkspace
try {
    $ErrorActionPreference = 'Continue'
    & 'C:\Users\dell\AppData\Roaming\npm\codex.cmd' exec -C $cOrderWorkspace `
      -m gpt-6-astra -c 'model_reasoning_effort="ultra"' `
      --dangerously-bypass-approvals-and-sandbox -o $cOrderFinal `
      'Use the actual native AGENTS.md and the authoritative complete task data/relay001/continuation_016_complex_order.md, problem_id=relay001/continuation_016_complex_order, reference_dir=data/relay001/continuation_016_complex_order.refs/. Perform the mandatory original-first native-memory and saved-assessment gate before opening any matching reference file. Then follow the complete new LANE_OBJECTIVE and selected proofs. This is one fresh gpt-6-astra/ultra lead: no helper/model delegation and no verifier call. Attack the actual central signed sum through a proved complex-order or growing-order remainder mechanism, or a justified equivalent route. Preserve every actual derivation, adverse test and source binding, and return a complete candidate or substantive checkpoint for the root. No minimum duration or token quota; no inherited acceptance or physical endpoint claim.' `
      2>&1 | Out-File -LiteralPath $cOrderLog -Encoding utf8
    $cOrderExit = $LASTEXITCODE
    if ($null -eq $cOrderExit) { $cOrderExit = 1 }
}
catch {
    $_ | Out-File -LiteralPath $cOrderLog -Append -Encoding utf8
    $cOrderExit = 1
}
finally {
    $cOrderState.state='terminal'
    $cOrderState.exit_code=$cOrderExit
    $cOrderState.finished_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    Save-COrderState
    Pop-Location
}
Write-Output ($cOrderState | ConvertTo-Json -Depth 10 -Compress)
exit $cOrderExit
