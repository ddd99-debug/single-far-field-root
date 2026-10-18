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
$manifest=Get-Content -Raw -LiteralPath (Inside 'input/inbox/B_002/FROZEN_MANIFEST.json')|ConvertFrom-Json
Check 'Frozen B002 manifest binding' ((Hash 'input/inbox/B_002/FROZEN_MANIFEST.json') -eq 'c372be7be314bb9e8867bf487bf215c6112b9f0535d0e1df20038514ae6e925f')
foreach($item in $manifest.files){
 $path='input/inbox/B_002/'+$item.path
 Check ('Frozen packet hash: '+$item.path) ((Hash $path) -eq $item.sha256)
 Check ('Frozen packet bytes: '+$item.path) ((Get-Item -LiteralPath (Inside $path)).Length -eq $item.bytes)
}
Check 'Exact B002 reviewed object' ((Hash 'input/inbox/B_002/B002_SOURCE_REGULARITY_ATTACK.md') -eq '8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb')
Check 'B001 duplicate proof identical' ((Hash 'input/inbox/B_002/B001_ACTUAL_MIXED_SYSTEM.md') -eq (Hash 'input/inbox/B_001/B001_ACTUAL_MIXED_SYSTEM.md'))
$freeze=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/FIRST_REPORT_FREEZE_003.json')|ConvertFrom-Json
Check 'Frozen first report 003' ((Hash $freeze.report_path) -eq $freeze.sha256)
Check 'First report exact hash' ($freeze.sha256 -eq '5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b')
Check 'Report frozen before later response' ($freeze.first_report_frozen_before_response -and -not $freeze.later_B_response_read -and -not $freeze.new_C_report_read)
$shaLine=(Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/FIRST_REPORT_003.sha256')).Trim()
Check 'Standalone first report checksum' ($shaLine -eq ($freeze.sha256+'  FIRST_REPORT_003.md'))
foreach($list in @('CHECKSUMS.sha256','CHECKSUMS_002.sha256')){
 foreach($line in [IO.File]::ReadAllLines((Inside ('results/R007_R1/'+$list)))){
  if($line -notmatch '^([0-9a-f]{64})\s+(.+)$'){throw 'Invalid prior checksum line'}
  $expected=$Matches[1];$name=$Matches[2]
  Check ('Immutable earlier package: '+$name) ((Hash ('results/R007_R1/'+$name)) -eq $expected)
 }
}
$ledger=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/READ_LEDGER_003.json')|ConvertFrom-Json
$catalog=Get-Content -Raw -LiteralPath (Inside 'input/REFERENCE_CATALOG.json')|ConvertFrom-Json
$lookup=@{}
foreach($item in $catalog.files){$lookup[$item.file.Replace('\','/')]=$item.sha256}
$bindings=@()
foreach($entry in $ledger.entries){
 $actual=Hash $entry.path
 Check ('Read source unchanged: '+$entry.path) ($actual -eq $entry.sha256)
 if($entry.mode -eq 'same_session_full_body_hash_reuse'){
  $prior=Get-Content -Raw -LiteralPath (Inside $entry.prior_ledger)|ConvertFrom-Json
  $matched=@($prior.entries|Where-Object {$_.path -eq $entry.path -and $_.sha256 -eq $actual})
  Check ('Same-session full-read binding: '+$entry.path) ($matched.Count -gt 0)
 }
 $prefix='data/cb2d/CB2D-R001-20261016.refs/'
 if($entry.path.StartsWith($prefix)){
  $key=$entry.path.Substring($prefix.Length)
  Check ('Historical catalog binding: '+$key) ($actual -eq $lookup[$key])
  $bindings+=,[ordered]@{path=$entry.path;sha256=$actual;catalog_sha256=$lookup[$key];matches=$true;read_mode=$entry.mode}
 }
}
$bodyEntries=@($ledger.entries|Where-Object {$_.path -eq 'input/inbox/B_002/B002_SOURCE_REGULARITY_ATTACK.md' -and $_.mode -eq 'numbered_body_read'})
$covered=New-Object 'System.Collections.Generic.HashSet[int]'
foreach($entry in $bodyEntries){for($i=$entry.read_start;$i -le $entry.read_end;$i++){[void]$covered.Add($i)}}
Check 'Full B002 body read coverage 1-500' ($covered.Count -eq 500 -and $covered.Contains(1) -and $covered.Contains(500))
$required=@('FIRST_REPORT_003.md','FIRST_REPORT_003.sha256','FIRST_REPORT_FREEZE_003.json','RESULT_003.md','REVIEW_SCOPE_003.md','READ_LEDGER_003.json','STATE_DELTA_003.json','DEPENDENCY_GRAPH_003.mmd')
foreach($name in $required){Check ('Required 003 artifact: '+$name) (Test-Path -LiteralPath (Join-Path $packageRoot $name))}
$state=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/STATE_DELTA_003.json')|ConvertFrom-Json
Check 'State/report hash binding' ($state.first_report.sha256 -eq $freeze.sha256)
Check 'State/report timestamp binding' ($state.first_report.frozen_at_utc -eq $freeze.frozen_at_utc)
Check 'Exact scoped checkpoint' ($state.terminal_verdict -eq 'CHECKPOINT' -and $state.evidence_status -eq 'AUDIT_FINDING_ONLY' -and $state.bounded_review_done)
Check 'No complete-chain or round termination' (-not $state.round_R007_done -and -not $state.counts_as_complete_M_N2_chain_review)
Check 'No local gap or self-accepted repair' (-not $state.local_theorem_gap_found -and -not $state.reviewer_authored_repair)
$clock=Get-Content -Raw -LiteralPath (Inside 'input/RUN_CLOCK.json')|ConvertFrom-Json
$expectedHardEnd=[DateTimeOffset]::Parse('2026-10-18T21:21:40.818543Z')
$clockHardEnd=[DateTimeOffset]$clock.hard_end_utc
$stateHardEnd=[DateTimeOffset]$state.hard_end_utc
Check 'Original hard end unchanged' ($clockHardEnd.UtcDateTime.Ticks -eq $expectedHardEnd.UtcDateTime.Ticks -and $stateHardEnd.UtcDateTime.Ticks -eq $expectedHardEnd.UtcDateTime.Ticks)
if($VerifyChecksums){
 foreach($line in [IO.File]::ReadAllLines((Inside 'results/R007_R1/CHECKSUMS_003.sha256'))){
  if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw 'Invalid 003 checksum line'}
  $expected=$Matches[1];$name=$Matches[2]
  Check ('003 package checksum: '+$name) ((Hash ('results/R007_R1/'+$name)) -eq $expected)
 }
}else{
 [IO.File]::WriteAllText((Join-Path $packageRoot 'SOURCE_HASH_CHECK_003.json'),($bindings|ConvertTo-Json -Depth 5)+[Environment]::NewLine,$utf8)
 [IO.File]::WriteAllLines((Join-Path $packageRoot 'INTEGRITY_RAW_LOG_003.txt'),@('Integrity check UTC: '+[DateTime]::UtcNow.ToString('o'))+$log.ToArray(),$utf8)
}
Write-Output 'Review 003 integrity checks complete; source/artifact binding evidence only.'
