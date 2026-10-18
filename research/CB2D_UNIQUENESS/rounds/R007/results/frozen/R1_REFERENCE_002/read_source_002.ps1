param([Parameter(Mandatory=$true)][string]$Path,[int]$Start=1,[int]$End=0,[Parameter(Mandatory=$true)][string]$Scope,[switch]$RecordOnly,[switch]$ReusePrior)
$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$targetPath=(Resolve-Path -LiteralPath $Path).Path
if(-not $targetPath.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside workspace'}
$bodyLines=[IO.File]::ReadAllLines($targetPath)
if($End -eq 0){$End=$bodyLines.Count}
$hash=(Get-FileHash -Algorithm SHA256 -LiteralPath $targetPath).Hash.ToLower()
$mode='numbered_body_read'
if($RecordOnly){$mode='prior_tool_read_in_current_review_record'}
$priorScope=$null
if($ReusePrior){
 $prior=Get-Content -Raw -LiteralPath 'results/R007_R1/READ_LEDGER.json'|ConvertFrom-Json
 $matches=@($prior.entries|Where-Object {$_.path -eq $Path.Replace('\','/') -and $_.sha256 -eq $hash})
 if($matches.Count -eq 0){throw 'No matching same-session prior body read'}
 $mode='same_session_full_body_hash_reuse';$priorScope=@($matches.scope)
}
$entry=[ordered]@{path=$Path.Replace('\','/');sha256=$hash;bytes=(Get-Item -LiteralPath $targetPath).Length;total_lines=$bodyLines.Count;read_start=$Start;read_end=$End;scope=$Scope;recorded_at_utc=[DateTime]::UtcNow.ToString('o');mode=$mode;prior_ledger=$(if($ReusePrior){'results/R007_R1/READ_LEDGER.json'}else{$null});prior_scope=$priorScope}
$ledgerPath=Join-Path $taskRoot 'results/R007_R1/READ_LEDGER_002.json'
if(Test-Path -LiteralPath $ledgerPath){$ledger=Get-Content -Raw -LiteralPath $ledgerPath | ConvertFrom-Json;$ledger.entries=@($ledger.entries)+@($entry)}else{$ledger=[ordered]@{review_context='R007_R1_002';problem_id='cb2d/CB2D-R001-20261016';entries=@($entry)}}
$utf8=New-Object System.Text.UTF8Encoding($false)
[IO.File]::WriteAllText($ledgerPath,($ledger|ConvertTo-Json -Depth 12)+[Environment]::NewLine,$utf8)
$entry|ConvertTo-Json -Depth 5 -Compress
if(-not $RecordOnly -and -not $ReusePrior){for($i=$Start-1;$i -lt $End;$i++){Write-Output ('{0}: {1}' -f ($i+1),$bodyLines[$i])}}
