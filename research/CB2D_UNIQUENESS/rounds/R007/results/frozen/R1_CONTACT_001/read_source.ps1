param([Parameter(Mandatory=$true)][string]$Path,[int]$Start=1,[int]$End=0,[Parameter(Mandatory=$true)][string]$Scope,[switch]$RecordOnly)
$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$targetPath=(Resolve-Path -LiteralPath $Path).Path
if(-not $targetPath.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside workspace'}
$bodyLines=[IO.File]::ReadAllLines($targetPath)
if($End -eq 0){$End=$bodyLines.Count}
$entry=[ordered]@{path=$Path.Replace('\','/');sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $targetPath).Hash.ToLower();bytes=(Get-Item -LiteralPath $targetPath).Length;total_lines=$bodyLines.Count;read_start=$Start;read_end=$End;scope=$Scope;read_utc=[DateTime]::UtcNow.ToString('o');mode=$(if($RecordOnly){'prior_tool_read_record'}else{'numbered_body_read'})}
$ledgerPath=Join-Path $taskRoot 'results/R007_R1/READ_LEDGER.json'
if(Test-Path -LiteralPath $ledgerPath){$ledger=Get-Content -Raw -LiteralPath $ledgerPath | ConvertFrom-Json;$ledger.entries=@($ledger.entries)+@($entry)}else{$ledger=[ordered]@{review_context='R007_R1';problem_id='cb2d/CB2D-R001-20261016';entries=@($entry)}}
$utf8=New-Object System.Text.UTF8Encoding($false)
[IO.File]::WriteAllText($ledgerPath,($ledger|ConvertTo-Json -Depth 12)+[Environment]::NewLine,$utf8)
$entry|ConvertTo-Json -Compress
if(-not $RecordOnly){for($i=$Start-1;$i -lt $End;$i++){Write-Output ('{0}: {1}' -f ($i+1),$bodyLines[$i])}}
