$ErrorActionPreference = 'Stop'
$workspaceRoot = 'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation'
$laneRoot = Join-Path $workspaceRoot 'results/c018_topology/T007/authors/B'
$readEntries = @(Get-Content -LiteralPath (Join-Path $laneRoot 'READ_LOG.jsonl') | ForEach-Object { ConvertFrom-Json $_ })
$extraPaths = @('data/c018_topology/T007.refs/USER_TASK.md','BOUNDARY_C102.json','INPUT_MANIFEST_C102.json','.agents/skills/obtain-immediate-conclusions/SKILL.md','.agents/skills/query-memory/SKILL.md')
$paths = @(@($readEntries.path) + $extraPaths | Sort-Object -Unique | Where-Object { $_ -notlike 'results/c018_topology/T007/authors/B/*' })
$rows = foreach ($sourcePath in $paths) {
  if ($sourcePath -match 'reviews[/\\]R[12][/\\]REPORT') { throw 'Forbidden review path in source list' }
  $absolute = [System.IO.Path]::GetFullPath((Join-Path $workspaceRoot $sourcePath))
  $rootPrefix = [System.IO.Path]::GetFullPath($workspaceRoot).TrimEnd('\','/') + '\'
  if (-not $absolute.StartsWith($rootPrefix,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Path outside workspace' }
  $currentHash = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
  $oldHashes = @($readEntries | Where-Object path -eq $sourcePath | Select-Object -ExpandProperty sha256 -Unique)
  [PSCustomObject]@{
    path=$sourcePath; bytes=(Get-Item -LiteralPath $absolute).Length; sha256=$currentHash
    first_read_hash_recorded=($oldHashes.Count -gt 0)
    matches_all_logged_hashes=if($oldHashes.Count -gt 0){ @($oldHashes | Where-Object { $_ -ne $currentHash }).Count -eq 0 }else{$null}
    note=if($oldHashes.Count -eq 0){'Read earlier in this turn before helper capture; this is a closeout hash, not a reconstructed first-read timestamp'}else{'Compared with all actual read-log hashes'}
  }
}
$report=[PSCustomObject]@{utc=[DateTime]::UtcNow.ToString('o');source_count=$rows.Count; mismatches=@($rows|Where-Object{$_.matches_all_logged_hashes -eq $false}).Count; sources=@($rows)}
$report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $laneRoot 'INPUT_HASH_AUDIT.json') -Encoding utf8
$report | Select-Object utc,source_count,mismatches | ConvertTo-Json -Compress

