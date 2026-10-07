$ErrorActionPreference='Stop'
$taskOut=Join-Path (Get-Location).Path 'results/c018_topology/T014/authors/H-forward'
$manifest=Get-Content -Raw INPUT_MANIFEST_C109.json | ConvertFrom-Json
$selected=@($manifest.entries | Where-Object { $_.staged_path -match 'C108/(RESULT|PRIOR_COMPARISON|RESUME)|authors/H/|analytic_foundations|infinite_inverse|C105/(PROOF|STATEMENT)' })
$oids=@('70394ae8c70ceb144ffa732ecb4b3a7616c71fbc','104bb9277f9f2fb59c30ce35c969cd1ceb5ec24f','26638e375f4e88f1155a59ecc9617774a320fccb','7377b840f3691c2e5d778452fd0699ce8c662108')
$indexed=@(Get-Content inputs/c107/BLOB_INDEX.jsonl | ForEach-Object { $entry=$_ | ConvertFrom-Json; if ($oids -contains $entry.blob_oid) { $entry } })
$records=@($selected+$indexed | ForEach-Object {
  $entry=$_
  $item=Get-Item -LiteralPath $entry.staged_path
  $hash=(Get-FileHash -Algorithm SHA256 -LiteralPath $entry.staged_path).Hash.ToLowerInvariant()
  [pscustomobject]@{path=$entry.staged_path;blob_oid=$entry.blob_oid;expected_bytes=$entry.bytes;actual_bytes=$item.Length;expected_sha256=$entry.sha256;actual_sha256=$hash;match=($entry.bytes -eq $item.Length -and $entry.sha256 -eq $hash)}
})
$report=[pscustomobject]@{role='H-forward';timestamp_utc=[DateTime]::UtcNow.ToString('o');basis='Exact current manifest entries and four targeted C107 OIDs; no corpus recensus';records=$records;all_match=(@($records | Where-Object {-not $_.match}).Count -eq 0)}
$report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $taskOut 'SOURCE_INTEGRITY.json') -Encoding utf8
$report | Select-Object role,timestamp_utc,all_match,@{Name='count';Expression={$_.records.Count}} | ConvertTo-Json
