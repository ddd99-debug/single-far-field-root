$ErrorActionPreference = 'Stop'
$workspaceBase = [System.IO.Path]::GetFullPath((Get-Location).Path)
$authorBase = [System.IO.Path]::GetFullPath((Join-Path $workspaceBase 'results/c018_topology/T029/authors/B'))
if (-not $authorBase.StartsWith($workspaceBase.TrimEnd('\') + '\', [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Author directory is outside the current workspace.' }
$manifestPath = Join-Path $authorBase 'CHECKSUMS.sha256'
$receiptPath = Join-Path $authorBase '012_SEAL_RETURN.json'
if ((Test-Path -LiteralPath $manifestPath) -or (Test-Path -LiteralPath $receiptPath)) { throw 'Checkpoint already sealed; do not overwrite. Use a new append-only seal if explicitly continued.' }
$fileRows = @(Get-ChildItem -LiteralPath $authorBase -File -Recurse | Where-Object { $_.FullName -ne $manifestPath -and $_.FullName -ne $receiptPath } | Sort-Object FullName)
$manifestRows = @($fileRows | ForEach-Object {
  $relativeName = $_.FullName.Substring($authorBase.Length + 1).Replace('\','/')
  $digest = (Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLowerInvariant()
  "$digest  $relativeName"
})
Set-Content -LiteralPath $manifestPath -Value $manifestRows -Encoding utf8
$verifiedRows = @(Get-Content -LiteralPath $manifestPath | ForEach-Object {
  if ($_ -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Invalid checksum line.' }
  $expectedDigest = $Matches[1]
  $relativeName = $Matches[2]
  $boundPath = [System.IO.Path]::GetFullPath((Join-Path $authorBase $relativeName))
  if (-not $boundPath.StartsWith($authorBase.TrimEnd('\') + '\', [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Checksum target escaped author directory.' }
  $actualDigest = (Get-FileHash -Algorithm SHA256 -LiteralPath $boundPath).Hash.ToLowerInvariant()
  [pscustomobject]@{ path=$relativeName; matched=($actualDigest -eq $expectedDigest) }
})
$badRows = @($verifiedRows | Where-Object { -not $_.matched })
$receipt = [ordered]@{
  seal_time_utc=[DateTime]::UtcNow.ToString('o')
  author_directory='results/c018_topology/T029/authors/B'
  checkpoint='first bounded return including requested M006 check'
  bound_files=$fileRows.Count
  verified_files=$verifiedRows.Count
  mismatches=$badRows
  all_matched=($badRows.Count -eq 0 -and $fileRows.Count -eq $verifiedRows.Count)
  checksum_manifest_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $manifestPath).Hash.ToLowerInvariant()
  excluded_self_referential_files=@('CHECKSUMS.sha256','012_SEAL_RETURN.json')
  mathematics_compute='No floating or symbolic mathematical computation run; this script performs artifact integrity only.'
  owned_service_requests_pending=0
  author_closure='M-owned; not asserted by this receipt'
}
$receiptJson = $receipt | ConvertTo-Json -Depth 5
Set-Content -LiteralPath $receiptPath -Value $receiptJson -Encoding utf8
$receiptJson
if (-not $receipt.all_matched) { throw 'Checkpoint integrity failed.' }
