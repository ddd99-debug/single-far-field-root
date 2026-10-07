$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$ownedPath = [IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T023/authors/A'))
if (-not $ownedPath.StartsWith($taskRoot.TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Owned path escaped workspace' }
$binding = Get-Content -LiteralPath (Join-Path $ownedPath '008_SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
if ($binding.mismatches -ne 0) { throw 'Frozen source mismatch' }
$required = @('RESULT.md','STATE_DELTA.json','ROLE_REGISTRY.json','DEPENDENCY_GRAPH.mmd','002_CURRENT_ENDPOINT_LOAD_SEED_ACTION.md','003_STABLE_PHYSICAL_FIELD_AND_CORRELATED_BOUND.md','004_FAILED_FIELD_ACTIONS_AND_SCOPE.md','005_FULL_COST_COMPARISON.md','007_READ_SCOPE_AND_EXECUTION.md','008_SOURCE_BINDINGS.json','009_BINDING_RUN_AND_LIMITS.json')
foreach ($file in $required) { if (-not (Test-Path -LiteralPath (Join-Path $ownedPath $file) -PathType Leaf)) { throw "Missing required file: $file" } }
$state = Get-Content -LiteralPath (Join-Path $ownedPath 'STATE_DELTA.json') -Raw | ConvertFrom-Json
$role = Get-Content -LiteralPath (Join-Path $ownedPath 'ROLE_REGISTRY.json') -Raw | ConvertFrom-Json
if ($state.terminal_verdict -ne 'CHECKPOINT' -or $state.pending_requests.Count -ne 0 -or $role.descendants.Count -ne 0) { throw 'Unexpected author return state' }
$receipt = [ordered]@{time_utc=[DateTime]::UtcNow.ToString('o');scope='Mechanical author packet checks only';required_files=$required.Count;frozen_manifest_matches=@($binding.files | Where-Object {$_.manifest_status -eq 'MATCH'}).Count;frozen_mismatches=$binding.mismatches;terminal_verdict=$state.terminal_verdict;pending_requests=$state.pending_requests.Count;mathematical_verification='NOT_SUBMITTED'}
$receiptPath = Join-Path $ownedPath '011_FINAL_PACKET_CHECK.json'
$checksumPath = Join-Path $ownedPath 'CHECKSUMS.sha256'
if ((Test-Path -LiteralPath $receiptPath) -or (Test-Path -LiteralPath $checksumPath)) { throw 'Append-only closeout output already exists' }
[IO.File]::WriteAllText($receiptPath, ($receipt | ConvertTo-Json -Depth 5) + "`n", [Text.UTF8Encoding]::new($false))
$files = @(Get-ChildItem -LiteralPath $ownedPath -File | Sort-Object Name)
$lines = foreach ($file in $files) { ((Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $file.Name) }
[IO.File]::WriteAllText($checksumPath, ($lines -join "`n") + "`n", [Text.UTF8Encoding]::new($false))
$bad = 0
foreach ($line in Get-Content -LiteralPath $checksumPath) {
 $parts = $line -split '  ',2
 $actual = (Get-FileHash -LiteralPath (Join-Path $ownedPath $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
 if ($actual -ne $parts[0]) { $bad++ }
}
[pscustomobject]@{receipt='011_FINAL_PACKET_CHECK.json';checksums='CHECKSUMS.sha256';files_bound=$files.Count;checksum_mismatches=$bad;terminal_verdict=$state.terminal_verdict;mathematical_verification='NOT_SUBMITTED'} | ConvertTo-Json
if ($bad -ne 0) { exit 2 }
