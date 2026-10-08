param(
  [Parameter(Mandatory=$true)][string]$RelativePath,
  [int]$StartLine=1,
  [int]$EndLine=0
)
$ErrorActionPreference='Stop'
$workspace=[IO.Path]::GetFullPath((Get-Location).Path)
$reviewDir=Join-Path $workspace 'results/c018_topology/T036/reviews/R2'
$packetDir=[IO.Path]::GetFullPath((Join-Path $workspace 'results/c018_topology/T036/review_packet002'))
$evidencePath=[IO.Path]::GetFullPath((Join-Path $workspace $RelativePath))
if (-not $evidencePath.StartsWith($packetDir+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Only the assigned packet is permitted by this evidence reader.' }
$hashBefore=(Get-FileHash -LiteralPath $evidencePath -Algorithm SHA256).Hash.ToLowerInvariant()
$lines=[IO.File]::ReadAllLines($evidencePath)
$lastLine=if($EndLine -eq 0){$lines.Length}else{[Math]::Min($EndLine,$lines.Length)}
if($StartLine -lt 1 -or $StartLine -gt $lastLine){throw 'Invalid line range'}
$record=[ordered]@{
  read_at_utc=[DateTime]::UtcNow.ToString('o'); path=$RelativePath.Replace('\','/');
  sha256=$hashBefore; bytes=(Get-Item -LiteralPath $evidencePath).Length;
  total_lines=$lines.Length; start_line=$StartLine; end_line=$lastLine;
  scope=if($StartLine -eq 1 -and $lastLine -eq $lines.Length){'FULL'}else{'PARTIAL'};
  reader='R2'; purpose='Independent pre-INITIAL_REPORT mathematical audit'
}
$record | ConvertTo-Json -Compress | Add-Content -LiteralPath (Join-Path $reviewDir 'READ_EVENTS.jsonl') -Encoding utf8
Write-Output ($record | ConvertTo-Json -Compress)
for($i=$StartLine-1;$i -lt $lastLine;$i++){Write-Output ('{0,4}: {1}' -f ($i+1),$lines[$i])}
$hashAfter=(Get-FileHash -LiteralPath $evidencePath -Algorithm SHA256).Hash.ToLowerInvariant()
if($hashBefore -ne $hashAfter){throw 'Evidence changed during read'}
