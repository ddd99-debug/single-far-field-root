param([Parameter(Mandatory=$true)][string]$Path,[int]$From=1,[int]$To=0,[string]$Use='dependency reconstruction')
$workspaceRoot = (Get-Location).Path
$resolvedFile = (Resolve-Path -LiteralPath $Path -ErrorAction Stop).Path
if (-not $resolvedFile.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
$sourceLines = [IO.File]::ReadAllLines($resolvedFile)
if ($To -eq 0) { $To = $sourceLines.Length }
if ($From -lt 1 -or $To -gt $sourceLines.Length -or $From -gt $To) { throw 'Invalid range' }
$digest = (Get-FileHash -LiteralPath $resolvedFile -Algorithm SHA256).Hash.ToLowerInvariant()
$record = [ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');path=$Path.Replace('\','/');sha256=$digest;bytes=(Get-Item -LiteralPath $resolvedFile).Length;total_lines=$sourceLines.Length;from=$From;to=$To;use=$Use;display_status='requested_full_range; model checks truncation separately'}
Add-Content -LiteralPath 'results/R008_R2/READ_EVENTS_001.jsonl' -Value ($record | ConvertTo-Json -Compress) -Encoding utf8
Write-Output ($record | ConvertTo-Json -Compress)
for ($lineIndex=$From-1; $lineIndex -lt $To; $lineIndex++) { '{0}: {1}' -f ($lineIndex+1),$sourceLines[$lineIndex] }
