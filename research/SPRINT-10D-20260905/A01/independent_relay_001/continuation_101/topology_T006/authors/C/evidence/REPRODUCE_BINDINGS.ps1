$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$ownRoot = Join-Path $taskRoot 'results/c018_topology/T006/authors/C'
$prefix = $taskRoot.TrimEnd('\','/') + [IO.Path]::DirectorySeparatorChar
if (-not ([IO.Path]::GetFullPath($ownRoot).StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase))) { throw 'Owner root outside workspace' }
$register = Get-Content -Raw -LiteralPath (Join-Path $ownRoot 'evidence/READ_REGISTER.json') | ConvertFrom-Json
$manifest = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C101.json') | ConvertFrom-Json
$binding = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'inputs/c101/C095_v003/DEPENDENCY_BINDING.json') | ConvertFrom-Json
$expected = @{}
foreach ($entry in $manifest.entries) { $expected[$entry.staged_path] = $entry.sha256 }
foreach ($entry in $binding.files) { $expected[$entry.staged_path] = $entry.sha256 }
$rows = foreach ($item in $register) {
  $full = [IO.Path]::GetFullPath((Join-Path $taskRoot $item.path))
  if (-not $full.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)) { throw 'Input path outside workspace' }
  $file = Get-Item -LiteralPath $full
  $sha = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
  $key = $item.path
  if ($key.StartsWith('inputs/c100/continuation_095/phase089/manuscript/')) { $key = $key.Replace('inputs/c100/continuation_095/phase089/manuscript/','inputs/c101/C095_v003/manuscript/') }
  $want = $expected[$key]
  $match = $null
  if ($want) { $match = ($sha -eq $want) }
  [ordered]@{ path=$item.path; read_scope=$item.read_scope; bytes=$file.Length; sha256=$sha; expected_sha256=$want; local_binding_match=$match }
}
$result = [ordered]@{ observed_utc=[DateTime]::UtcNow.ToString('o'); baseline=$manifest.baseline; semantics='Content-read scopes are explicit; a whole-file hash is not full content review. No Git/live HEAD assertion.'; entries=@($rows) }
$result | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $ownRoot 'evidence/READ_HASHES.json') -Encoding utf8
$mismatch = @($rows | Where-Object { $_.local_binding_match -eq $false })
$summary = [ordered]@{ read_hash_entries=@($rows).Count; checked_bindings=@($rows | Where-Object { $null -ne $_.local_binding_match }).Count; mismatches=$mismatch.Count; mathematical_computation='none; hashes only'; all_owned_requests_returned=$true }
$summary | ConvertTo-Json | Tee-Object -FilePath (Join-Path $ownRoot 'evidence/BINDING_CHECK_STDOUT.txt')
if ($mismatch.Count -gt 0) { throw 'Staged source binding mismatch; see READ_HASHES.json' }
