[CmdletBinding()]
param([switch]$Start)
$ErrorActionPreference = 'Stop'
if (-not $Start) { throw 'Preparation only. The root must explicitly invoke this new one-shot launcher with -Start; no process has been started.' }

$mBorelWorkspace = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation'
$mBorelId = 'relay001/continuation_016_mellin_borel'
$mBorelLogDir = Join-Path $mBorelWorkspace ('logs/' + $mBorelId)
$mBorelPrepDir = Join-Path $mBorelLogDir 'preparation'
$mBorelConfig = Get-Content -LiteralPath (Join-Path $mBorelPrepDir 'LAUNCH_CONFIG.json') -Raw | ConvertFrom-Json
if ($mBorelConfig.problem_id -ne $mBorelId -or $mBorelConfig.state -ne 'PREPARED_NOT_LAUNCHED') { throw 'Unexpected preparation configuration.' }
function Assert-MBorelHash([string]$LiteralPath, [string]$Expected) {
    $mBorelHash = (Get-FileHash -LiteralPath $LiteralPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($mBorelHash -ne $Expected) { throw ('Prepared file changed: ' + $LiteralPath) }
}
$mBorelInput = Join-Path $mBorelWorkspace $mBorelConfig.input_path
$mBorelRefRoot = Join-Path $mBorelWorkspace $mBorelConfig.reference_dir
Assert-MBorelHash $mBorelInput $mBorelConfig.input_sha256
Assert-MBorelHash (Join-Path $mBorelRefRoot 'REFS_BINDINGS.json') $mBorelConfig.refs_bindings_sha256
Assert-MBorelHash (Join-Path $mBorelRefRoot 'CHECKSUMS.sha256') $mBorelConfig.refs_checksums_sha256
Assert-MBorelHash (Join-Path $mBorelWorkspace 'AGENTS.md') $mBorelConfig.generation_AGENTS_sha256
Assert-MBorelHash $PSCommandPath $mBorelConfig.launcher_sha256
$mBorelBindings = Get-Content -LiteralPath (Join-Path $mBorelRefRoot 'REFS_BINDINGS.json') -Raw | ConvertFrom-Json
foreach ($mBorelFile in $mBorelBindings.selected_complete_original_references) {
    $mBorelStaged = [System.IO.Path]::GetFullPath((Join-Path $mBorelWorkspace $mBorelFile.staged_workspace_path))
    $mBorelAllowed = [System.IO.Path]::GetFullPath($mBorelRefRoot) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $mBorelStaged.StartsWith($mBorelAllowed, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Staged path escapes this matching reference directory.' }
    Assert-MBorelHash $mBorelStaged $mBorelFile.sha256
    if ((Get-Item -LiteralPath $mBorelStaged).Length -ne $mBorelFile.bytes) { throw 'Staged source byte length changed.' }
}
foreach ($mBorelFile in $mBorelBindings.new_task_files) {
    $mBorelStaged = [System.IO.Path]::GetFullPath((Join-Path $mBorelRefRoot $mBorelFile.path))
    $mBorelAllowed = [System.IO.Path]::GetFullPath($mBorelRefRoot) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $mBorelStaged.StartsWith($mBorelAllowed,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Task path escapes matching refs.' }
    Assert-MBorelHash $mBorelStaged $mBorelFile.sha256
    if ((Get-Item -LiteralPath $mBorelStaged).Length -ne $mBorelFile.bytes) { throw 'Task file byte length changed.' }
}
$mBorelExpected = @($mBorelBindings.selected_complete_original_references | ForEach-Object { $_.staged_relative_path }) + @($mBorelBindings.new_task_files | ForEach-Object { $_.path }) + @('REFS_BINDINGS.json','CHECKSUMS.sha256')
$mBorelActual = @(Get-ChildItem -LiteralPath $mBorelRefRoot -Recurse -File | ForEach-Object { [System.IO.Path]::GetRelativePath($mBorelRefRoot,$_.FullName).Replace('\','/') })
if (@(Compare-Object ($mBorelExpected | Sort-Object) ($mBorelActual | Sort-Object)).Count -ne 0) { throw 'Unexpected missing or extra matching reference file.' }
if ((Get-Item -LiteralPath $mBorelInput).Length -ne $mBorelBindings.input_bytes) { throw 'Input byte length changed.' }
if (@(Get-ChildItem -LiteralPath $mBorelLogDir -Force | Where-Object { $_.Name -ne 'preparation' }).Count -ne 0) { throw 'Existing non-preparation log state; refusing duplicate.' }

foreach ($mBorelUnused in @((Join-Path $mBorelWorkspace ('results/' + $mBorelId)), (Join-Path $mBorelWorkspace ('memory/' + $mBorelId)))) {
    if (Test-Path -LiteralPath $mBorelUnused) { throw ('Preserve existing native state; refusing an uncertain or duplicate launch: ' + $mBorelUnused) }
}
$mBorelLog = Join-Path $mBorelLogDir 'native.log'
$mBorelFinal = Join-Path $mBorelLogDir 'final.md'
$mBorelStatus = Join-Path $mBorelLogDir 'run_status.json'
$mBorelLock = Join-Path $mBorelLogDir 'launch.lock'
foreach ($mBorelUnused in @($mBorelLog,$mBorelFinal,$mBorelStatus,$mBorelLock)) {
    if (Test-Path -LiteralPath $mBorelUnused) { throw ('Preserve existing one-shot evidence: ' + $mBorelUnused) }
}
# Atomic lock is created only by an actual authorized launch, never preparation.
$mBorelLockStream = [System.IO.File]::Open($mBorelLock,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write,[System.IO.FileShare]::None)
$mBorelLockStream.Dispose()
$mBorelState = [ordered]@{
    state='running'; problem_id=$mBorelId; model='gpt-6-astra'; effort='ultra'; fresh_session=$true
    effective_backend_identity='UNVERIFIED'; requested_helpers=0; internal_verifier_authorized=$false
    input_sha256=$mBorelConfig.input_sha256; refs_bindings_sha256=$mBorelConfig.refs_bindings_sha256
    started_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    exit_code=$null; finished_at_utc=$null
}
function Save-MBorelState {
    [System.IO.File]::WriteAllText($mBorelStatus, ($mBorelState | ConvertTo-Json -Depth 10), [System.Text.UTF8Encoding]::new($false))
}
Save-MBorelState
Write-Output ($mBorelState | ConvertTo-Json -Depth 10 -Compress)
$mBorelExit = 1
Push-Location -LiteralPath $mBorelWorkspace
try {
    $ErrorActionPreference = 'Continue'
    & 'C:\Users\dell\AppData\Roaming\npm\codex.cmd' exec -C $mBorelWorkspace `
      -m gpt-6-astra -c 'model_reasoning_effort="ultra"' `
      --dangerously-bypass-approvals-and-sandbox -o $mBorelFinal `
      'Use the actual native AGENTS.md and the authoritative complete task data/relay001/continuation_016_mellin_borel.md, problem_id=relay001/continuation_016_mellin_borel, reference_dir=data/relay001/continuation_016_mellin_borel.refs/. Perform the mandatory original-first native-memory and saved-assessment gate before opening any matching reference file. Then follow the complete new LANE_OBJECTIVE and selected proofs. This is one fresh gpt-6-astra/ultra lead: no helper/model delegation and no verifier call. After the saved original-first gate, independently audit the complete new good-radius, translation, endpoint and local Mellin proofs and their full dependencies, then make a substantive attempt on the actual forced full C_b-Q C_a Borel singularity or signed exponential-type lower. Mathematical method is autonomous; do not replace the forced value by a generic free-head response. No source or verifier status is a premise. Preserve every actual derivation, adverse test and source binding, and return a complete candidate or substantive checkpoint for the root. No minimum duration or token quota; no inherited acceptance or physical endpoint claim.' `
      2>&1 | Out-File -LiteralPath $mBorelLog -Encoding utf8
    $mBorelExit = $LASTEXITCODE
    if ($null -eq $mBorelExit) { $mBorelExit = 1 }
}
catch {
    $_ | Out-File -LiteralPath $mBorelLog -Append -Encoding utf8
    $mBorelExit = 1
}
finally {
    $mBorelState.state='terminal'
    $mBorelState.exit_code=$mBorelExit
    $mBorelState.finished_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    Save-MBorelState
    Pop-Location
}
Write-Output ($mBorelState | ConvertTo-Json -Depth 10 -Compress)
exit $mBorelExit
