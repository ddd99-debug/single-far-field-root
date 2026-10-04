$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outRoot = Join-Path $taskRoot 'results/c018_topology/T014/authors/H-full'
$oid = '1c2a7b3f76f9db7ebae46a7612f3db2cd6011840'
$entry = @(Get-Content -LiteralPath (Join-Path $taskRoot 'inputs/c107/BLOB_INDEX.jsonl') | Where-Object { $_.Contains($oid) } | ForEach-Object { $_ | ConvertFrom-Json })
if ($entry.Count -ne 1) { throw 'Expected one exact index entry' }
$e = $entry[0]
$path = [IO.Path]::GetFullPath((Join-Path $taskRoot $e.staged_path))
if (-not $path.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
$f = Get-Item -LiteralPath $path
$hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
$row = [pscustomobject]@{path=$e.staged_path; blob_oid=$oid; expected_bytes=$e.bytes; actual_bytes=$f.Length; expected_sha256=$e.sha256; actual_sha256=$hash; matches=($f.Length -eq $e.bytes -and $hash -eq $e.sha256); read_scope='FULL 170 lines'; author_status='EXPLICIT_TEXT_UNADJUDICATED'}
$row | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $outRoot 'SOURCE_VALIDATION_C037.json')
$row | ConvertTo-Json -Depth 5
if (-not $row.matches) { throw 'Binding mismatch' }
