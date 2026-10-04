param([Parameter(Mandatory=$true)][string]$Path,[int]$Start=1,[int]$End=0)
$ErrorActionPreference='Stop'
$ws=(Get-Location).Path
$packet=[IO.Path]::GetFullPath((Join-Path $ws 'results/c018_topology/T015/review_packet001'))
$resolved=[IO.Path]::GetFullPath((Join-Path $packet $Path))
if(-not $resolved.StartsWith($packet+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside frozen packet'}
$lines=[IO.File]::ReadAllLines($resolved)
if($End -eq 0){$End=$lines.Length}
if($Start -lt 1 -or $End -gt $lines.Length -or $End -lt $Start){throw "Invalid range $Start $End for $($lines.Length) lines"}
$record=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');path=$Path;start=$Start;end=$End;total=$lines.Length;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $resolved).Hash.ToLowerInvariant()}
$record | ConvertTo-Json -Compress | Add-Content -LiteralPath (Join-Path $PSScriptRoot 'READ_EVENTS.jsonl') -Encoding utf8
Write-Output "SOURCE $Path L$Start-L$End / $($lines.Length)"
for($i=$Start-1;$i -lt $End;$i++){Write-Output ('{0}: {1}' -f ($i+1),$lines[$i])}
