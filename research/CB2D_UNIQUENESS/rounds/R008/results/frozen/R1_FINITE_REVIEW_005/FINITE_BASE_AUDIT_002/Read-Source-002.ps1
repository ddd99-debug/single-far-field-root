param([Parameter(Mandatory=$true)][string]$Source, [int]$Start=1, [int]$End=0, [string]$Use='audit input')
$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$resolved = (Resolve-Path -LiteralPath $Source).Path
if (-not $resolved.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
$raw = [IO.File]::ReadAllText($resolved)
$lines = [IO.File]::ReadAllLines($resolved)
if ($End -eq 0) { $End = $lines.Length }
if ($Start -lt 1 -or $End -gt $lines.Length -or $End -lt $Start) { throw 'Invalid reading interval' }
$selected = $lines[($Start-1)..($End-1)]
if (($selected -join "`n").Length -gt 31000) { throw 'Split this read into smaller ranges' }
$relative = [IO.Path]::GetRelativePath($workspace, $resolved).Replace('\','/')
$record = [ordered]@{utc=[DateTime]::UtcNow.ToString('o');path=$relative;sha256=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $resolved).Length;total_lines=$lines.Length;start_line=$Start;end_line=$End;use=$Use;display='line-numbered; verify tool output is not truncated'}
$record | ConvertTo-Json -Compress | Add-Content -LiteralPath 'results/R008_R1/FINITE_BASE_AUDIT_002/READ_EVENTS_002.jsonl' -Encoding utf8
Write-Output ($record | ConvertTo-Json -Compress)
for ($n=$Start; $n -le $End; $n++) { Write-Output ('{0,5}: {1}' -f $n, $lines[$n-1]) }
