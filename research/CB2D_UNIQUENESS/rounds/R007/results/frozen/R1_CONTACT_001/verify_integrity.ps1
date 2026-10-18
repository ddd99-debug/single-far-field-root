param([switch]$VerifyChecksums)
$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$packageRoot=Join-Path $taskRoot 'results/R007_R1'
$utf8=New-Object System.Text.UTF8Encoding($false)
$log=New-Object System.Collections.Generic.List[string]
function Check([string]$Label,[bool]$Passed){
  $line=('{0}: {1}' -f $Label,$Passed)
  $script:log.Add($line)
  Write-Output $line
  if(-not $Passed){throw $Label}
}
function Inside([string]$Relative){
  $resolved=(Resolve-Path -LiteralPath (Join-Path $taskRoot $Relative)).Path
  if(-not $resolved.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside workspace'}
  return $resolved
}
$freeze=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/FIRST_REPORT_FREEZE.json') | ConvertFrom-Json
Check 'Frozen first report hash' ((Get-FileHash -LiteralPath (Inside $freeze.report_path) -Algorithm SHA256).Hash.ToLower() -eq $freeze.report_sha256)
$manifest=Get-Content -Raw -LiteralPath (Inside 'input/frozen_contact/FROZEN_MANIFEST.json') | ConvertFrom-Json
foreach($item in $manifest.files){
  $path=Inside ('input/frozen_contact/'+$item.path)
  Check ('Frozen input hash: '+$item.path) ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower() -eq $item.sha256)
  Check ('Frozen input bytes: '+$item.path) ((Get-Item -LiteralPath $path).Length -eq $item.bytes)
}
$ledger=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/READ_LEDGER.json') | ConvertFrom-Json
$catalog=Get-Content -Raw -LiteralPath (Inside 'input/REFERENCE_CATALOG.json') | ConvertFrom-Json
$lookup=@{}
foreach($item in $catalog.files){$lookup[$item.file.Replace('\','/')]=$item.sha256}
$sourceChecks=@()
foreach($entry in $ledger.entries){
  $path=Inside $entry.path
  $actual=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()
  Check ('Read-source unchanged: '+$entry.path) ($actual -eq $entry.sha256)
  $prefix='data/cb2d/CB2D-R001-20261016.refs/'
  if($entry.path.StartsWith($prefix)){
    $key=$entry.path.Substring($prefix.Length)
    $record=[ordered]@{path=$entry.path;sha256=$actual;catalog_sha256=$lookup[$key];matches=($actual -eq $lookup[$key])}
    $sourceChecks+=,$record
    Check ('Catalog binding: '+$key) $record.matches
  }
}
$clock=Get-Content -Raw -LiteralPath (Inside 'input/RUN_CLOCK.json') | ConvertFrom-Json
Check 'Original hard end retained' ($clock.hard_end_utc -eq '2026-10-18T21:21:40.818543+00:00')
$required=@('FIRST_REPORT.md','RESULT.md','REVIEW_SCOPE.md','READ_LEDGER.json','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','FIRST_REPORT_FREEZE.json','FIRST_REPORT.sha256')
foreach($name in $required){Check ('Required artifact: '+$name) (Test-Path -LiteralPath (Join-Path $packageRoot $name))}
$state=Get-Content -Raw -LiteralPath (Inside 'results/R007_R1/STATE_DELTA.json') | ConvertFrom-Json
Check 'State delta report binding' ($state.first_report.sha256 -eq $freeze.report_sha256)
Check 'Local result only' ($state.terminal_verdict -eq 'CHECKPOINT' -and $state.bounded_review_done -and -not $state.round_R007_done -and -not $state.canonical_state_mutated)
if($VerifyChecksums){
  foreach($line in [IO.File]::ReadAllLines((Inside 'results/R007_R1/CHECKSUMS.sha256'))){
    if($line -match '^([0-9a-f]{64})  (.+)$'){
      $expected=$Matches[1];$relative=$Matches[2]
      $path=Inside ('results/R007_R1/'+$relative)
      Check ('Package checksum: '+$relative) ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower() -eq $expected)
    }else{throw 'Invalid checksum line'}
  }
}else{
  [IO.File]::WriteAllText((Join-Path $packageRoot 'SOURCE_HASH_CHECK.json'),($sourceChecks|ConvertTo-Json -Depth 6)+[Environment]::NewLine,$utf8)
  [IO.File]::WriteAllLines((Join-Path $packageRoot 'INTEGRITY_RAW_LOG.txt'),@('Integrity check UTC: '+[DateTime]::UtcNow.ToString('o'))+$log.ToArray(),$utf8)
}
Write-Output 'Integrity checks complete. These checks certify file bindings only, not mathematical validity.'
