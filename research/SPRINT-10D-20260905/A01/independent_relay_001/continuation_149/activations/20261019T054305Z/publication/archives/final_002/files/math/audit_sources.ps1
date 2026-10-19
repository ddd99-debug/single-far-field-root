$ErrorActionPreference = 'Stop'
$taskRoot = [IO.Path]::GetFullPath((Get-Location).Path)
$taskPrefix = $taskRoot.TrimEnd('\') + '\'
$registry = Get-Content -LiteralPath 'data/c149.refs/FIXED_SOURCE_MAP.json' -Raw | ConvertFrom-Json
$scope = Get-Content -LiteralPath 'results/c149/READ_SCOPE.json' -Raw | ConvertFrom-Json
$rows = foreach ($entry in $registry.sources) {
  $resolved = [IO.Path]::GetFullPath((Join-Path $taskRoot $entry.local_path))
  if (-not $resolved.StartsWith($taskPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Source path outside activation' }
  $item = Get-Item -LiteralPath $resolved
  $hash = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
  [ordered]@{
    id=$entry.id; path=$entry.local_path; bytes=$item.Length;
    expected_bytes=$entry.utf8_bytes; sha256=$hash; expected_sha256=$entry.sha256;
    bytes_match=($item.Length -eq $entry.utf8_bytes);
    sha256_match=($hash -eq $entry.sha256);
    author_full_read=($scope.full_reads -contains $entry.local_path)
  }
}
$readRows = foreach ($path in $scope.full_reads) {
  $resolved = [IO.Path]::GetFullPath((Join-Path $taskRoot $path))
  if (-not $resolved.StartsWith($taskPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read path outside activation' }
  $item = Get-Item -LiteralPath $resolved
  [ordered]@{path=$path; bytes=$item.Length; sha256=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$result = [ordered]@{
  generated_utc=[DateTime]::UtcNow.ToString('o'); immutable_source_count=@($rows).Count;
  all_51_match=(@($rows).Count -eq 51 -and @($rows | Where-Object { -not $_.bytes_match -or -not $_.sha256_match }).Count -eq 0);
  immutable_sources=$rows; full_read_file_hashes=$readRows;
  mathematical_status='Byte checks are not proof validation and do not count unread sources as read.'
}
$out = Join-Path $taskRoot 'results/c149/SOURCE_BYTE_AUDIT.json'
if (-not (Test-Path -LiteralPath (Join-Path $taskRoot 'results/c149/CLOSEOUT_FREEZE.json'))) {
 [IO.File]::WriteAllText($out, ($result | ConvertTo-Json -Depth 8), [Text.UTF8Encoding]::new($false))
}
Write-Output ('Immutable source count: ' + $result.immutable_source_count)
Write-Output ('All 51 byte/SHA256 checks match: ' + $result.all_51_match)
Write-Output ('Recorded complete reads: ' + @($readRows).Count)
if (-not $result.all_51_match) { throw 'Source byte audit failed' }
