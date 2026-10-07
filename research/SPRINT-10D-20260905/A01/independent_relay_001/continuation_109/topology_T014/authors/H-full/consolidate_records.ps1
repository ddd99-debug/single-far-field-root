$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outRoot = [IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T014/authors/H-full'))
if (-not $outRoot.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace output' }
$peers = @(
 'results/c018_topology/T014/lead/TWO_SIDED_LENS_ATTEMPT_001.md',
 'results/c018_topology/T014/lead/CRITICAL_COLLAR_DRAFT002.md',
 'results/c018_topology/T014/authors/H-forward/GEOMETRY_CONSTANTS_002.md',
 'results/c018_topology/T014/authors/H-forward/DTN_PARAMETRIX_POINTER_003.md',
 'results/c018_topology/T014/authors/H-forward/GAUGED_DTN_DERIVATION_004.md',
 'results/c018_topology/T014/authors/H-forward/TRACE_LIFT_CONSTANTS_005.md',
 'results/c018_topology/T014/authors/H-forward/LEAD_DRAFT002_INTERFACE_006.md',
 'results/c018_topology/T014/authors/H-forward/BACKWARD_VOLTERRA_INVERSE_007.md',
 'results/c018_topology/T014/authors/Attack-prior/GEOMETRY_AND_INVERSE_002.md',
 'results/c018_topology/T014/authors/Attack-prior/SEED_REPAIR_CLASSIFICATION_003.md'
)
$bindings = foreach ($rel in $peers) {
 $f = Get-Item -LiteralPath (Join-Path $taskRoot $rel)
 [pscustomobject]@{path=$rel; bytes=$f.Length; sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant(); status='AUTHOR_RESEARCH'; binding_scope='consolidation snapshot; no future edit inherits read coverage'}
}
$bindings | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $outRoot 'CURRENT_AUTHOR_SOURCE_BINDINGS.json')
$channels=@('immediate_conclusions','toy_examples','counterexamples','big_decisions','subgoals','proof_steps','failed_paths','verification_reports','branch_states','events')
$records = foreach ($channel in $channels) {
 $path=Join-Path $taskRoot ('memory/c018_topology/T014/'+$channel+'.jsonl')
 if (Test-Path -LiteralPath $path) {
  Get-Content -LiteralPath $path | ForEach-Object {
   $entry=$_ | ConvertFrom-Json
   if ($entry.record.role -eq 'H-full' -or $entry.record.branch_id -eq 'H-full-source-core') { $_ }
  }
 }
}
$records | Set-Content -Encoding utf8 -LiteralPath (Join-Path $outRoot 'NATIVE_MEMORY_SNAPSHOT.jsonl')
$changes=@(
 [pscustomobject]@{file='S0_FAR_LEVEL_BUDGET_005.md'; before_sha256='e3a110fdebe609a9af119bb37c5cde699806b14ea01d584c0970c30fb84da1c4'; change='Appended fixed original S0/sigma/delta conditional clarification; earlier text preserved'},
 [pscustomobject]@{file='NONLINEAR_SOURCE_LOAD_003.md'; before_sha256='3783ee2debf5c56ff1f0fff5fdca673ec853158b953f7eb34bfaf52b4727a0fb'; change='Appended exact C037 predecessor comparison; earlier derivation preserved'}
)
$changes | ForEach-Object { $_ | Add-Member -NotePropertyName after_sha256 -NotePropertyValue ((Get-FileHash -LiteralPath (Join-Path $outRoot $_.file) -Algorithm SHA256).Hash.ToLowerInvariant()) }
$changes | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $outRoot 'ADDITIVE_REPAIR_BINDINGS.json')
$jsonCount=0
Get-ChildItem -LiteralPath $outRoot -File -Filter '*.json' | ForEach-Object { Get-Content -LiteralPath $_.FullName -Raw | ConvertFrom-Json | Out-Null; $jsonCount++ }
$check=[pscustomobject]@{role='H-full'; current_author_bindings=$bindings.Count; native_records_exported=@($records).Count; json_files_parsed=$jsonCount; output_directory=$outRoot; pending_owned_requests=0; verdict='CHECKPOINT'; status='consolidation checks completed; not proof verification'}
$check | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $outRoot 'CONSOLIDATION_CHECK.json')
$check | ConvertTo-Json -Depth 5
