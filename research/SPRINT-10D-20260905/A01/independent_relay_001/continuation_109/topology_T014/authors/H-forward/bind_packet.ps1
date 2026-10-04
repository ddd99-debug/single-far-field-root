$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$taskOut=[System.IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T014/authors/H-forward'))
if (-not $taskOut.StartsWith($taskRoot+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Output outside workspace' }
$jsonFiles=Get-ChildItem -LiteralPath $taskOut -Filter '*.json' -File
foreach($file in $jsonFiles) { $null=Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json }
$required=@('RESULT.md','STATEMENT.md','PROOF.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','REQUEST_LEDGER.json','READ_SCOPE_AND_PREDECESSORS.md','RESUME.md')
foreach($name in $required) { if (-not (Test-Path -LiteralPath (Join-Path $taskOut $name))) { throw ('Missing '+$name) } }
$records=Get-ChildItem -LiteralPath $taskOut -File -Recurse | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' -and $_.Name -ne 'PACKET_BINDING_RETURN.json' } | Sort-Object FullName | ForEach-Object {
  $rel=$_.FullName.Substring($taskOut.Length+1).Replace('\','/')
  $hash=(Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLowerInvariant()
  $hash+'  '+$rel
}
$records | Set-Content -LiteralPath (Join-Path $taskOut 'CHECKSUMS.sha256') -Encoding utf8
[pscustomobject]@{role='H-forward';timestamp_utc=[DateTime]::UtcNow.ToString('o');json_parse='PASS';required_files='PASS';bound_count=@($records).Count;proof_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $taskOut 'PROOF.md')).Hash.ToLowerInvariant();statement_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $taskOut 'STATEMENT.md')).Hash.ToLowerInvariant();checksum_manifest_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $taskOut 'CHECKSUMS.sha256')).Hash.ToLowerInvariant();acceptance='NONE_AUTHOR_ONLY'} | ConvertTo-Json -Depth 5
