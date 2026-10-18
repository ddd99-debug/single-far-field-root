param([switch]$VerifyChecksums)
$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$packageRoot=Join-Path $taskRoot 'results/R007_R1'
$utf8=New-Object System.Text.UTF8Encoding($false)
$log=New-Object System.Collections.Generic.List[string]
function Inside([string]$Relative){
 $resolved=(Resolve-Path -LiteralPath (Join-Path $taskRoot $Relative)).Path
 if(-not $resolved.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside workspace'}
 return $resolved
}
function Check([string]$Label,[bool]$Passed){
 $line=('{0}: {1}' -f $Label,$Passed);$script:log.Add($line);Write-Output $line
 if(-not $Passed){throw $Label}
}
function Hash([string]$Relative){return (Get-FileHash -Algorithm SHA256 -LiteralPath (Inside $Relative)).Hash.ToLower()}
$manifest=Get-Content -Raw -LiteralPath (Inside 'input/frozen_reference_v1/FROZEN_MANIFEST.json')|ConvertFrom-Json
$candidate='input/frozen_reference_v1/'+$manifest.file
Check 'Frozen A002 manifest hash' ((Hash $candidate) -eq $manifest.sha256)
Check 'Frozen A002 manifest bytes' ((Get-Item -LiteralPath (Inside $candidate)).Length -eq $manifest.bytes)
$bManifest=Get-Content -Raw -LiteralPath (Inside 'input/inbox/B_001/FROZEN_MANIFEST.json')|ConvertFrom-Json
$bEntry=$bManifest.files|Where-Object {$_.path -eq 'B001_ACTUAL_MIXED_SYSTEM.md'}
Check 'B001 comparator manifest hash' ((Hash 'input/inbox/B_001/B001_ACTUAL_MIXED_SYSTEM.md') -eq $bEntry.sha256)
$freeze=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/FIRST_REPORT_FREEZE_002.json')|ConvertFrom-Json
Check 'Frozen report 002 hash' ((Hash $freeze.report_path) -eq $freeze.report_sha256)
foreach($line in [IO.File]::ReadAllLines((Inside 'results/R007_R1/CHECKSUMS.sha256'))){
 if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw 'Invalid old manifest line'}
 $expected=$Matches[1];$name=$Matches[2]
 Check ('Immutable contact package: '+$name) ((Hash ('results/R007_R1/'+$name)) -eq $expected)
}
$ledger=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/READ_LEDGER_002.json')|ConvertFrom-Json
$prior=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/READ_LEDGER.json')|ConvertFrom-Json
$catalog=Get-Content -Raw -LiteralPath (Inside 'input/REFERENCE_CATALOG.json')|ConvertFrom-Json
$lookup=@{}
foreach($item in $catalog.files){$lookup[$item.file.Replace('\','/')]=$item.sha256}
$bindings=@()
foreach($entry in $ledger.entries){
 $actual=Hash $entry.path
 Check ('Read-source unchanged: '+$entry.path) ($actual -eq $entry.sha256)
 if($entry.mode -eq 'same_session_full_body_hash_reuse'){
  $old=@($prior.entries|Where-Object {$_.path -eq $entry.path -and $_.sha256 -eq $actual})
  Check ('Same-session prior read binding: '+$entry.path) ($old.Count -gt 0)
 }
 $prefix='data/cb2d/CB2D-R001-20261016.refs/'
 if($entry.path.StartsWith($prefix)){
  $key=$entry.path.Substring($prefix.Length)
  Check ('Historical catalog: '+$key) ($actual -eq $lookup[$key])
  $bindings+=,[ordered]@{path=$entry.path;sha256=$actual;catalog_sha256=$lookup[$key];matches=($actual -eq $lookup[$key]);read_mode=$entry.mode}
 }
}
$required=@('FIRST_REPORT_002.md','FIRST_REPORT_002.sha256','FIRST_REPORT_FREEZE_002.json','RESULT_002.md','REVIEW_SCOPE_002.md','READ_LEDGER_002.json','STATE_DELTA_002.json','DEPENDENCY_GRAPH_002.mmd')
foreach($name in $required){Check ('Required 002 artifact: '+$name) (Test-Path -LiteralPath (Join-Path $packageRoot $name))}
$state=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/STATE_DELTA_002.json')|ConvertFrom-Json
Check 'State/report binding' ($state.first_report.sha256 -eq $freeze.report_sha256)
Check 'Bounded source review only' ($state.terminal_verdict -eq 'CHECKPOINT' -and $state.bounded_review_done -and -not $state.round_R007_done -and -not $state.counts_as_complete_M_N2_chain_review)
$clock=Get-Content -Raw -LiteralPath (Inside 'input/RUN_CLOCK.json')|ConvertFrom-Json
Check 'Original hard end unchanged' ($clock.hard_end_utc -eq '2026-10-18T21:21:40.818543+00:00')
if($VerifyChecksums){
 foreach($line in [IO.File]::ReadAllLines((Inside 'results/R007_R1/CHECKSUMS_002.sha256'))){
  if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw 'Invalid 002 checksum line'}
  $expected=$Matches[1];$name=$Matches[2]
  Check ('002 package checksum: '+$name) ((Hash ('results/R007_R1/'+$name)) -eq $expected)
 }
}else{
 [IO.File]::WriteAllText((Join-Path $packageRoot 'SOURCE_HASH_CHECK_002.json'),($bindings|ConvertTo-Json -Depth 5)+[Environment]::NewLine,$utf8)
 [IO.File]::WriteAllLines((Join-Path $packageRoot 'INTEGRITY_RAW_LOG_002.txt'),@('Integrity check UTC: '+[DateTime]::UtcNow.ToString('o'))+$log.ToArray(),$utf8)
}
Write-Output 'Review 002 integrity checks complete; file-binding evidence only.'
