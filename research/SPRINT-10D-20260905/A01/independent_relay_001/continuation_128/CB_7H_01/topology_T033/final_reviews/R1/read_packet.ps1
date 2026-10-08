param([Parameter(Mandatory=$true)][string]$Name,[int]$Start=1,[int]$End=0)
$ErrorActionPreference='Stop'
$packet=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../final_candidate002'))
if ([IO.Path]::GetFileName($Name) -ne $Name) { throw 'Only a packet basename is permitted' }
$path=Join-Path $packet $Name
try {
  $lines=@(Get-Content -LiteralPath $path -Encoding utf8)
  if ($End -eq 0) { $End=$lines.Count }
  if ($Start -lt 1 -or $End -gt $lines.Count -or $Start -gt $End) { throw 'Invalid read range' }
  $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  $record=[pscustomobject]@{utc=[DateTime]::UtcNow.ToString('o');path=$Name;start=$Start;end=$End;total_lines=$lines.Count;sha256=$hash}
  Add-Content -LiteralPath (Join-Path $PSScriptRoot 'READ_EVENTS.jsonl') -Value ($record | ConvertTo-Json -Compress) -Encoding utf8
  Write-Output ('FILE '+$Name+' LINES '+$Start+'-'+$End+' / '+$lines.Count+' SHA256 '+$hash)
  for ($i=$Start; $i -le $End; $i++) { Write-Output ('{0:D4}: {1}' -f $i,$lines[$i-1]) }
} catch {
  Add-Content -LiteralPath (Join-Path $PSScriptRoot 'TOOL_FAILURES.jsonl') -Value ([pscustomobject]@{utc=[DateTime]::UtcNow.ToString('o');operation='read_packet';file=$Name;start=$Start;end=$End;error=$_.Exception.Message} | ConvertTo-Json -Compress) -Encoding utf8
  throw
}
