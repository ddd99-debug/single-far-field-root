$ErrorActionPreference='Stop'
$runRoot=(Get-Location).Path
$base='results/cb2d/CB2D-R001-20261016'
$ref='data/cb2d/CB2D-R001-20261016.refs'
function Check-Hash($path,$expected,$bytes=$null){
  $actual=(Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLower()
  $length=(Get-Item -LiteralPath $path).Length
  $ok=($actual -eq $expected) -and (($null -eq $bytes) -or ($length -eq $bytes))
  [pscustomobject]@{path=$path;expected_sha256=$expected;sha256=$actual;bytes=$length;passed=$ok}
}
$inputReport=@()
$baseline=Get-Content -Raw "$ref/INPUT_VERIFICATION.json" | ConvertFrom-Json
foreach($row in $baseline.files){$name=Split-Path -Leaf $row.path; $inputReport+=Check-Hash "$ref/$name" $row.sha256 $row.bytes}
$inputReport+=Check-Hash 'data/cb2d/CB2D-R001-20261016.md' '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876' 3827
$clock=Get-Content -Raw "$ref/RUN_CLOCK.json" | ConvertFrom-Json
$clockOk=($clock.T0_unix -eq 1792119497 -and $clock.HARD_END_unix -eq 1792133897 -and $clock.no_new_long_tasks_after_unix -eq 1792132997 -and $clock.reset_forbidden)
$aux=@('INPUT_VERIFICATION.json','RUN_CLOCK.json','SOURCE_CATALOG.json') | ForEach-Object {[pscustomobject]@{path="$ref/$_";sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath "$ref/$_").Hash.ToLower();note='Current exact hash recorded; no invented initial independent hash'}}
$sourceReport=@()
$catalog=Get-Content -Raw "$ref/SOURCE_CATALOG.json" | ConvertFrom-Json
foreach($row in $catalog){$sourceReport+=Check-Hash $row.local_path $row.sha256 $row.bytes}
$adds=Get-Content "$ref/SOURCE_ADDITIONS.jsonl" | ForEach-Object {$_|ConvertFrom-Json}
foreach($row in $adds){$sourceReport+=Check-Hash "$ref/$($row.local_path)" $row.sha256 $row.bytes}
$packetReport=@()
foreach($role in @('pde_review','physics_review')){
 foreach($packet in @('packet','addon_002')){
  $dir="$base/reviews/$role/$packet"
  foreach($row in (Get-Content -Raw "$dir/FROZEN_MANIFEST.json" | ConvertFrom-Json)){
   $packetReport+=Check-Hash "$dir/$($row.path)" $row.sha256 $row.bytes
  }
 }
}
$reportChecks=@()
foreach($role in @('pde_review','physics_review')){
 foreach($stage in @('FIRST','SECOND')){
  $freeze=Get-Content -Raw "$base/reviews/$role/${stage}_REPORT_FREEZE.json"|ConvertFrom-Json
  $reportChecks+=Check-Hash "$base/reviews/$role/${stage}_REPORT.md" $freeze.report_sha256
 }
}
$nativePaths=@('AGENTS.md')+@(rg --files --hidden mcp .agents .codex)
$native=$nativePaths|ForEach-Object{[pscustomobject]@{path=($_ -replace '\\','/');sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $_).Hash.ToLower();bytes=(Get-Item -LiteralPath $_).Length}}
@{observed_at_utc=[DateTime]::UtcNow.ToString('o');baseline='user-supplied installed copy, not reread outside workspace';files=$native} | ConvertTo-Json -Depth 10 | Set-Content -Encoding utf8 'runtime/NATIVE_SOURCE_FINAL_HASHES.json'
$allOk=(@($inputReport|Where-Object{-not $_.passed}).Count -eq 0 -and @($sourceReport|Where-Object{-not $_.passed}).Count -eq 0 -and @($packetReport|Where-Object{-not $_.passed}).Count -eq 0 -and @($reportChecks|Where-Object{-not $_.passed}).Count -eq 0 -and $clockOk)
$report=[ordered]@{observed_at_utc=[DateTime]::UtcNow.ToString('o');all_passed=$allOk;clock_fields_match=$clockOk;inputs=$inputReport;auxiliary_current_hashes=$aux;historical_sources=$sourceReport;frozen_packet_copies=$packetReport;frozen_reports=$reportChecks;original_catalog_statuses_unchanged=(@($catalog|Where-Object status -ne 'ACQUIRED_NOT_READ').Count -eq 0);blueprint_verified_exists=(Test-Path "$base/blueprint_verified.md")}
$report|ConvertTo-Json -Depth 20|Set-Content -Encoding utf8 'runtime/INPUT_FINAL_INTEGRITY.json'
$summary=[pscustomobject]@{all_passed=$allOk;input_checks=$inputReport.Count;source_checks=$sourceReport.Count;frozen_copy_checks=$packetReport.Count;report_checks=$reportChecks.Count;clock_matches=$clockOk;native_hashed=$native.Count;verified_file_absent=(-not $report.blueprint_verified_exists)}
$summary|ConvertTo-Json
if(-not $allOk -or $report.blueprint_verified_exists){throw 'Final integrity check failed'}
