param([Parameter(Mandatory=$true)][string]$Path,[int]$Start=1,[int]$End=2147483647)
$base = (Get-Location).Path
$resolved = (Resolve-Path -LiteralPath $Path).Path
if (-not $resolved.StartsWith($base + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
$lines = [IO.File]::ReadAllLines($resolved)
$last = [Math]::Min($End,$lines.Length)
$record = [ordered]@{role='R003/C';actual_read_utc=[DateTime]::UtcNow.ToString('o');path=$Path;sha256=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant();first_line=$Start;last_line=$last;total_lines=$lines.Length;mechanism='C_read.ps1 exact selected lines emitted'}
$record | ConvertTo-Json -Compress | Add-Content -LiteralPath runtime/C_READING_LEDGER.jsonl -Encoding utf8
$record | ConvertTo-Json -Compress
for ($n=$Start;$n -le $last;$n++) { '{0}: {1}' -f $n,$lines[$n-1] }
