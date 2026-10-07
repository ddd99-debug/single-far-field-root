param([string]$InputPath,[int]$From=1,[int]$Count=0)
$ErrorActionPreference='Stop'
$taskRoot='G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation'
$taskOut=Join-Path $taskRoot 'results/c018_topology/T007/authors/B'
$resolved=(Resolve-Path -LiteralPath (Join-Path $taskRoot $InputPath)).Path
if (-not $resolved.StartsWith(([IO.Path]::GetFullPath($taskRoot)+[IO.Path]::DirectorySeparatorChar),[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
if ($InputPath -match 'reviews[/\\]R[12]') { throw 'Forbidden reviewer exposure' }
$lines=Get-Content -LiteralPath $resolved
$last=if ($Count -eq 0) {$lines.Count} else {[Math]::Min($lines.Count,$From+$Count-1)}
$entry=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');path=$InputPath;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $resolved).Hash.ToLower();first_line=$From;last_line=$last;total_lines=$lines.Count}
$entry | ConvertTo-Json -Compress | Add-Content -LiteralPath (Join-Path $taskOut 'READ_LOG.jsonl') -Encoding UTF8
$entry | ConvertTo-Json -Compress
for($i=$From-1;$i -lt $last;$i++){ '{0}: {1}' -f ($i+1),$lines[$i] }
