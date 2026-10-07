param([Parameter(Mandatory=$true)][string]$Path, [int]$Start=1, [int]$Count=0)
$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$resolved=(Resolve-Path -LiteralPath $Path).Path
if(-not $resolved.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Read outside workspace forbidden'}
$out=Join-Path $workspace 'results/c018_topology/T018/authors/C'
$lines=[IO.File]::ReadAllLines($resolved)
$last=if($Count -eq 0){$lines.Length}else{[Math]::Min($lines.Length,$Start+$Count-1)}
$hash=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
$record=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');path=$Path;sha256=$hash;lines=$lines.Length;read_start=$Start;read_end=$last;command='read_source.ps1';status='READ'}
($record|ConvertTo-Json -Compress)|Add-Content -LiteralPath (Join-Path $out 'READ_EVENTS.jsonl')
$header="SOURCE $Path SHA256 $hash LINES $Start-$last/$($lines.Length)"
$body=($lines[($Start-1)..($last-1)] -join "`n")
($header+"`n"+$body+"`n")|Add-Content -LiteralPath (Join-Path $out 'RAW_READ_OUTPUT.txt')
Write-Output $header
Write-Output $body
