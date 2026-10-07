$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outRoot = Join-Path $taskRoot 'results/c018_topology/T014/authors/H-full'
$manifest = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C109.json') | ConvertFrom-Json
$selected = @($manifest.entries | Where-Object { $_.staged_path -match 'inputs/c109/C108/(RESULT|PRIOR_COMPARISON|RESUME|topology_T013/authors/H/)|inputs/c108/C095/manuscript/appendices/(analytic_foundations|infinite_inverse)\.tex|inputs/c108/C105/(PROOF|STATEMENT)\.md' })
$oidSet = @('70394ae8c70ceb144ffa732ecb4b3a7616c71fbc','104bb9277f9f2fb59c30ce35c969cd1ceb5ec24f','26638e375f4e88f1155a59ecc9617774a320fccb','7377b840f3691c2e5d778452fd0699ce8c662108','b4ae7a65c5f8ba4d0e3ef8359e5a18e8129dfe6a')
$indexed = @(Get-Content -LiteralPath (Join-Path $taskRoot 'inputs/c107/BLOB_INDEX.jsonl') | Where-Object { $line = $_; @($oidSet | Where-Object { $line.Contains($_) }).Count -gt 0 } | ForEach-Object { $_ | ConvertFrom-Json })
$rows = foreach ($e in @($selected)+@($indexed)) {
  $path = [IO.Path]::GetFullPath((Join-Path $taskRoot $e.staged_path))
  if (-not $path.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
  $f = Get-Item -LiteralPath $path
  $hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  [pscustomobject]@{path=$e.staged_path; blob_oid=$e.blob_oid; expected_bytes=$e.bytes; actual_bytes=$f.Length; expected_sha256=$e.sha256; actual_sha256=$hash; matches=($f.Length -eq $e.bytes -and $hash -eq $e.sha256)}
}
$rows | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $outRoot 'SOURCE_VALIDATION_002.json')
$rows | Select-Object path,matches | Format-Table -AutoSize
if (@($rows | Where-Object { -not $_.matches }).Count -gt 0) { throw 'Binding mismatch' }
