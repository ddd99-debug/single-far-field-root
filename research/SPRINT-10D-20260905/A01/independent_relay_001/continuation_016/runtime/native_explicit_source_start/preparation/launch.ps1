[CmdletBinding()]
param([switch]$Start)
$ErrorActionPreference = 'Stop'
if (-not $Start) { throw 'Preparation only. The root must explicitly invoke this new one-shot launcher with -Start; no process has been started.' }

$explicitSourceWorkspace = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\generation'
$explicitSourceId = 'relay001/continuation_016_explicit_source'
$explicitSourceLogDir = Join-Path $explicitSourceWorkspace ('logs/' + $explicitSourceId)
$explicitSourcePrepDir = Join-Path $explicitSourceLogDir 'preparation'
$explicitSourceConfig = Get-Content -LiteralPath (Join-Path $explicitSourcePrepDir 'LAUNCH_CONFIG.json') -Raw | ConvertFrom-Json
if ($explicitSourceConfig.problem_id -ne $explicitSourceId -or $explicitSourceConfig.state -ne 'PREPARED_NOT_LAUNCHED') { throw 'Unexpected preparation configuration.' }
function Assert-ExplicitSourceHash([string]$LiteralPath, [string]$Expected) {
    $explicitSourceHash = (Get-FileHash -LiteralPath $LiteralPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($explicitSourceHash -ne $Expected) { throw ('Prepared file changed: ' + $LiteralPath) }
}
$explicitSourceInput = Join-Path $explicitSourceWorkspace $explicitSourceConfig.input_path
$explicitSourceRefRoot = Join-Path $explicitSourceWorkspace $explicitSourceConfig.reference_dir
Assert-ExplicitSourceHash $explicitSourceInput $explicitSourceConfig.input_sha256
Assert-ExplicitSourceHash (Join-Path $explicitSourceRefRoot 'REFS_BINDINGS.json') $explicitSourceConfig.refs_bindings_sha256
Assert-ExplicitSourceHash (Join-Path $explicitSourceRefRoot 'CHECKSUMS.sha256') $explicitSourceConfig.refs_checksums_sha256
Assert-ExplicitSourceHash (Join-Path $explicitSourceWorkspace 'AGENTS.md') $explicitSourceConfig.generation_AGENTS_sha256
Assert-ExplicitSourceHash $PSCommandPath $explicitSourceConfig.launcher_sha256
$explicitSourceBindings = Get-Content -LiteralPath (Join-Path $explicitSourceRefRoot 'REFS_BINDINGS.json') -Raw | ConvertFrom-Json
foreach ($explicitSourceFile in $explicitSourceBindings.selected_complete_original_references) {
    $explicitSourceStaged = [System.IO.Path]::GetFullPath((Join-Path $explicitSourceWorkspace $explicitSourceFile.staged_workspace_path))
    $explicitSourceAllowed = [System.IO.Path]::GetFullPath($explicitSourceRefRoot) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $explicitSourceStaged.StartsWith($explicitSourceAllowed, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Staged path escapes this matching reference directory.' }
    Assert-ExplicitSourceHash $explicitSourceStaged $explicitSourceFile.sha256
    if ((Get-Item -LiteralPath $explicitSourceStaged).Length -ne $explicitSourceFile.bytes) { throw 'Staged source byte length changed.' }
}
foreach ($explicitSourceFile in $explicitSourceBindings.new_task_files) {
    $explicitSourceStaged = [System.IO.Path]::GetFullPath((Join-Path $explicitSourceRefRoot $explicitSourceFile.path))
    $explicitSourceAllowed = [System.IO.Path]::GetFullPath($explicitSourceRefRoot) + [System.IO.Path]::DirectorySeparatorChar
    if (-not $explicitSourceStaged.StartsWith($explicitSourceAllowed,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Task path escapes matching refs.' }
    Assert-ExplicitSourceHash $explicitSourceStaged $explicitSourceFile.sha256
    if ((Get-Item -LiteralPath $explicitSourceStaged).Length -ne $explicitSourceFile.bytes) { throw 'Task file byte length changed.' }
}
$explicitSourceExpected = @($explicitSourceBindings.selected_complete_original_references | ForEach-Object { $_.staged_relative_path }) + @($explicitSourceBindings.new_task_files | ForEach-Object { $_.path }) + @('REFS_BINDINGS.json','CHECKSUMS.sha256')
$explicitSourceActual = @(Get-ChildItem -LiteralPath $explicitSourceRefRoot -Recurse -File | ForEach-Object { [System.IO.Path]::GetRelativePath($explicitSourceRefRoot,$_.FullName).Replace('\','/') })
if (@(Compare-Object ($explicitSourceExpected | Sort-Object) ($explicitSourceActual | Sort-Object)).Count -ne 0) { throw 'Unexpected missing or extra matching reference file.' }
if ((Get-Item -LiteralPath $explicitSourceInput).Length -ne $explicitSourceBindings.input_bytes) { throw 'Input byte length changed.' }
if (@(Get-ChildItem -LiteralPath $explicitSourceLogDir -Force | Where-Object { $_.Name -ne 'preparation' }).Count -ne 0) { throw 'Existing non-preparation log state; refusing duplicate.' }

foreach ($explicitSourceUnused in @((Join-Path $explicitSourceWorkspace ('results/' + $explicitSourceId)), (Join-Path $explicitSourceWorkspace ('memory/' + $explicitSourceId)))) {
    if (Test-Path -LiteralPath $explicitSourceUnused) { throw ('Preserve existing native state; refusing an uncertain or duplicate launch: ' + $explicitSourceUnused) }
}
$explicitSourceLog = Join-Path $explicitSourceLogDir 'native.log'
$explicitSourceFinal = Join-Path $explicitSourceLogDir 'final.md'
$explicitSourceStatus = Join-Path $explicitSourceLogDir 'run_status.json'
$explicitSourceLock = Join-Path $explicitSourceLogDir 'launch.lock'
foreach ($explicitSourceUnused in @($explicitSourceLog,$explicitSourceFinal,$explicitSourceStatus,$explicitSourceLock)) {
    if (Test-Path -LiteralPath $explicitSourceUnused) { throw ('Preserve existing one-shot evidence: ' + $explicitSourceUnused) }
}
# Atomic lock is created only by an actual authorized launch, never preparation.
$explicitSourceLockStream = [System.IO.File]::Open($explicitSourceLock,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write,[System.IO.FileShare]::None)
$explicitSourceLockStream.Dispose()
$explicitSourceState = [ordered]@{
    state='running'; problem_id=$explicitSourceId; model='gpt-6-astra'; effort='ultra'; fresh_session=$true
    effective_backend_identity='UNVERIFIED'; requested_helpers=0; internal_verifier_authorized=$false
    input_sha256=$explicitSourceConfig.input_sha256; refs_bindings_sha256=$explicitSourceConfig.refs_bindings_sha256
    started_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    exit_code=$null; finished_at_utc=$null
}
function Save-ExplicitSourceState {
    [System.IO.File]::WriteAllText($explicitSourceStatus, ($explicitSourceState | ConvertTo-Json -Depth 10), [System.Text.UTF8Encoding]::new($false))
}
Save-ExplicitSourceState
Write-Output ($explicitSourceState | ConvertTo-Json -Depth 10 -Compress)
$explicitSourceExit = 1
Push-Location -LiteralPath $explicitSourceWorkspace
try {
    $ErrorActionPreference = 'Continue'
    & 'C:\Users\dell\AppData\Roaming\npm\codex.cmd' exec -C $explicitSourceWorkspace `
      -m gpt-6-astra -c 'model_reasoning_effort="ultra"' `
      --dangerously-bypass-approvals-and-sandbox -o $explicitSourceFinal `
      'Use the actual native AGENTS.md and the authoritative complete task data/relay001/continuation_016_explicit_source.md, problem_id=relay001/continuation_016_explicit_source, reference_dir=data/relay001/continuation_016_explicit_source.refs/. Perform the mandatory original-first native-memory and saved-assessment gate before opening or listing any matching reference. After both real saves, read the new LANE_OBJECTIVE, REFERENCE_SCOPE and FIRST_READ_INDEX. This is one fresh gpt-6-astra/ultra lead, no helpers or other model calls and no verifier. Read the complete new explicit-source proof/audit and necessary new arguments, then make a substantive independent attack on COMPLETE Psi1=M1+R1, defined by full N9--N18/N21, with no unsolved recurrence substituted. Prove a signed lower that survives the retained whole E7 error, determine exact cancellation or a structural contrary result, or establish a materially new precise first obstruction. Keep both radii, all angular and radial indices, shifts, parity, commutator, finite heads and actual fixed coefficients. Do not merely repeat W1 nonzero or that the seventh-factorial error is small; M1 alone is not Psi1. Mathematical method is autonomous: joint analytic Mellin closure, holonomic identities, complex Borel or direct full-coefficient analysis are options, not premises. You may explore and then test a new idea. The complete tangential and all-orders AUTHOR references are testable auxiliary results, not actual-source conclusions. Consult the old 174 complete sources ON DEMAND, with full load-bearing proofs checked before relying on them. No verifier status is a premise and no live other-lane output is allowed. Preserve every actual derivation, counterattack, source binding, code version, failed attempt and raw owned report. Return a complete CANDIDATE or substantive CHECKPOINT to root. No minimum duration/token quota, no inherited acceptance, and no physical endpoint claim from an auxiliary type result.' `
      2>&1 | Out-File -LiteralPath $explicitSourceLog -Encoding utf8
    $explicitSourceExit = $LASTEXITCODE
    if ($null -eq $explicitSourceExit) { $explicitSourceExit = 1 }
}
catch {
    $_ | Out-File -LiteralPath $explicitSourceLog -Append -Encoding utf8
    $explicitSourceExit = 1
}
finally {
    $explicitSourceState.state='terminal'
    $explicitSourceState.exit_code=$explicitSourceExit
    $explicitSourceState.finished_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    Save-ExplicitSourceState
    Pop-Location
}
Write-Output ($explicitSourceState | ConvertTo-Json -Depth 10 -Compress)
exit $explicitSourceExit
