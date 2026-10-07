param(
  [Parameter(Mandatory=$true)][string]$Source,
  [int]$Start = 1,
  [int]$Count = 120
)
$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outRoot = Join-Path $taskRoot 'results/c018_topology/T027/resume_bridge001/R1'
$resolved = [IO.Path]::GetFullPath((Join-Path $taskRoot $Source))
if (-not $resolved.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
if ($Source -match 'C122_INTERRUPTION_REVIEW_AND_BRIDGE_SCOPE|resume_bridge001[/\\](R2|R3|A|P)([/\\]|$)') { throw 'Forbidden independent-review exposure' }
$hashBefore = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
$lines = @(Get-Content -LiteralPath $resolved -Encoding utf8)
$end = [Math]::Min($lines.Count, $Start + $Count - 1)
if ($Start -lt 1 -or $Start -gt $lines.Count -or $Count -lt 1) { throw 'Invalid range' }
$scope = if ($Start -eq 1 -and $end -eq $lines.Count) { 'FULL' } else { 'PARTIAL' }
$receipt = [ordered]@{utc=[DateTime]::UtcNow.ToString('o'); path=$Source.Replace('\','/'); sha256=$hashBefore; bytes=(Get-Item -LiteralPath $resolved).Length; total_lines=$lines.Count; start=$Start; end=$end; displayed_extent=$scope; semantics='Lines displayed for independent human/model semantic read; hash alone is not a read or proof.'}
Write-Output ($receipt | ConvertTo-Json -Compress)
for ($i=$Start; $i -le $end; $i++) { Write-Output ('{0,4}: {1}' -f $i,$lines[$i-1]) }
$hashAfter = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
if ($hashBefore -ne $hashAfter) { throw 'Source changed during read' }
Add-Content -LiteralPath (Join-Path $outRoot 'READ_LOG.jsonl') -Value ($receipt | ConvertTo-Json -Compress) -Encoding utf8
