param([Parameter(Mandatory=$true)][string]$Path,[int]$From=1,[int]$To=0,[string]$Use='PZERO independent dependency reconstruction')
$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$full=[IO.Path]::GetFullPath((Join-Path $root $Path))
if(-not $full.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside cwd'}
$lines=[IO.File]::ReadAllLines($full)
if($To -eq 0){$To=$lines.Length}
if($From -lt 1 -or $To -gt $lines.Length -or $To -lt $From){throw 'Invalid range'}
$entry=[ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');path=$Path.Replace('\','/');sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $full).Length;total_lines=$lines.Length;from=$From;to=$To;use=$Use}
$log=Join-Path $root 'results/R008_R2/PZERO_AUDIT_002/READ_EVENTS_002.jsonl'
[IO.File]::AppendAllText($log,($entry|ConvertTo-Json -Compress)+[char]10,(New-Object System.Text.UTF8Encoding($false)))
$entry|ConvertTo-Json -Compress
for($i=$From;$i -le $To;$i++){'{0}: {1}' -f $i,$lines[$i-1]}
