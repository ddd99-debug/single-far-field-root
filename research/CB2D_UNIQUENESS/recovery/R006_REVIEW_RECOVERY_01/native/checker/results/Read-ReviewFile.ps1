param([Parameter(Mandatory=$true)][string]$Path,[int]$Start=1,[int]$End=2147483647)
$root=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$resolved=(Resolve-Path -LiteralPath (Join-Path $root $Path)).Path
if (-not $resolved.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {throw 'Outside checker workspace'}
$lines=@(Get-Content -LiteralPath $resolved -Encoding utf8)
$last=[Math]::Min($End,$lines.Count)
$ledger=Join-Path $PSScriptRoot 'READ_LEDGER.json'
$records=@()
if (Test-Path -LiteralPath $ledger) {$records=@(Get-Content -Raw -LiteralPath $ledger | ConvertFrom-Json)}
$records += [pscustomobject]@{path=[IO.Path]::GetRelativePath($root,$resolved).Replace('\','/');sha256=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLower();bytes=(Get-Item -LiteralPath $resolved).Length;total_lines=$lines.Count;read_scope=$(if($Start -eq 1 -and $last -eq $lines.Count){'full'}else{'partial'});start_line=$Start;end_line=$last;read_at_utc=[DateTime]::UtcNow.ToString('o');reader='independent recovery checker';method='local full text or specified lines; not inherited author ledger'}
ConvertTo-Json -InputObject $records -Depth 8 | Set-Content -LiteralPath $ledger -Encoding utf8
Write-Output $Path
for($i=$Start-1;$i -lt $last;$i++){Write-Output ('{0}: {1}' -f ($i+1),$lines[$i])}
