param([Parameter(Mandatory=$true)][string]$RelativePath,[int]$Skip=0,[int]$Take=0)
$ErrorActionPreference='Stop'
$taskRoot='G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$outRoot=Join-Path $taskRoot 'results\c018_topology\T007\authors\A'
$source=[IO.Path]::GetFullPath((Join-Path $taskRoot $RelativePath))
if (-not $source.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
if ($RelativePath -match 'reviews[/\\]R[12][/\\]REPORT') { throw 'Forbidden lead-only report' }
$lines=[IO.File]::ReadAllLines($source)
$end=if ($Take -gt 0) { [Math]::Min($lines.Length,$Skip+$Take) } else { $lines.Length }
$record=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');path=$RelativePath;sha256=(Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLower();bytes=(Get-Item -LiteralPath $source).Length;total_lines=$lines.Length;first_line=$Skip+1;last_line=$end;exposure='LOCAL_ONLY'}
($record|ConvertTo-Json -Compress)|Add-Content -LiteralPath (Join-Path $outRoot 'READ_LOG.jsonl') -Encoding utf8
$render=for ($i=$Skip;$i -lt $end;$i++) { '{0}: {1}' -f ($i+1),$lines[$i] }
($record|ConvertTo-Json -Compress)|Add-Content -LiteralPath (Join-Path $outRoot 'READ_TRANSCRIPT.txt') -Encoding utf8
$render|Add-Content -LiteralPath (Join-Path $outRoot 'READ_TRANSCRIPT.txt') -Encoding utf8
$record|ConvertTo-Json -Compress
$render
