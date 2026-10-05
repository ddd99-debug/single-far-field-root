$ErrorActionPreference = 'Stop'
$workspaceRoot = (Get-Location).Path
$ownedRoot = Join-Path $workspaceRoot 'results/c018_topology/T021/authors/C'
$expectedSuffix = 'continuation_097\native\generation'
if (-not $workspaceRoot.EndsWith($expectedSuffix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Run from the exact generation workspace.' }
$catalog = Get-Content -LiteralPath (Join-Path $ownedRoot 'SOURCE_READ_CATALOG.json') -Raw | ConvertFrom-Json
$mainManifest = Get-Content -LiteralPath (Join-Path $workspaceRoot 'INPUT_MANIFEST_C116.json') -Raw | ConvertFrom-Json
$suppManifest = Get-Content -LiteralPath (Join-Path $workspaceRoot 'SUPPLEMENTAL_INPUT_MANIFEST_C116_001.json') -Raw | ConvertFrom-Json
$expected = @{}
foreach ($entry in $mainManifest.entries) { $expected[$entry.staged_path.Replace('\','/')] = $entry.sha256.ToLowerInvariant() }
foreach ($entry in $suppManifest.entries) { $expected[$entry.native_alias.Replace('\','/')] = $entry.sha256.ToLowerInvariant() }
$expected['inputs/c107/corpus_text/80e2fef5e381da2dcf779d69a439a0db9c0715e1.txt'] = 'b599688b4a67ce52f68294c7c2a2c521e00245e78119cbba889d28e70d00f8ec'
$records = @()
foreach ($source in $catalog.sources) {
  $relativePath = $source.path.Replace('\','/')
  $absolutePath = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $relativePath))
  if (-not $absolutePath.StartsWith($workspaceRoot + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Read path outside generation workspace.' }
  $file = Get-Item -LiteralPath $absolutePath
  $actualHash = (Get-FileHash -LiteralPath $absolutePath -Algorithm SHA256).Hash.ToLowerInvariant()
  $expectedHash = $expected[$relativePath]
  $match = if ($expectedHash) { $actualHash -eq $expectedHash } else { $null }
  $records += [ordered]@{ path=$relativePath; read_scope=$source.read_scope; bytes=$file.Length; sha256=$actualHash; expected_sha256=$expectedHash; frozen_binding_matches=$match }
}
$mismatches = @($records | Where-Object { $_.frozen_binding_matches -eq $false })
$doc = [ordered]@{ schema='c116-author-c-source-binding-v1'; observed_utc=[DateTimeOffset]::UtcNow.ToString('o'); hash_observation='After the documented reads; frozen sources compared to explicit staged manifests. Dynamic current-file hash is not claimed to have been observed at its first read.'; files=$records; expected_matches=@($records | Where-Object { $_.frozen_binding_matches -eq $true }).Count; mismatches=$mismatches; acceptance_inherited=$false }
$manifestOut = Join-Path $ownedRoot 'SOURCE_MANIFEST.json'
$returnOut = Join-Path $ownedRoot 'BINDING_ACTUAL_RETURN.json'
if ((Test-Path -LiteralPath $manifestOut) -or (Test-Path -LiteralPath $returnOut)) { throw 'Immutable binding outputs already exist; do not overwrite. Copy this script with a new numbered output name to reproduce.' }
$utf8 = New-Object System.Text.UTF8Encoding($false)
[IO.File]::WriteAllText($manifestOut, ($doc | ConvertTo-Json -Depth 8), $utf8)
$return = [ordered]@{ observed_utc=[DateTimeOffset]::UtcNow.ToString('o'); total_sources=$records.Count; frozen_matches=$doc.expected_matches; mismatches=$mismatches.Count; source_manifest_sha256=(Get-FileHash -LiteralPath $manifestOut -Algorithm SHA256).Hash.ToLowerInvariant(); mathematical_computation=$false; scope='Byte binding only, no proof verification'; output_directory=$ownedRoot }
$jsonReturn = $return | ConvertTo-Json -Depth 5
[IO.File]::WriteAllText($returnOut, $jsonReturn, $utf8)
Write-Output $jsonReturn
if ($mismatches.Count -gt 0) { throw 'Frozen source binding mismatch; inspect SOURCE_MANIFEST.json.' }
