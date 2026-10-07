$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T030').Path
$fail=[Collections.Generic.List[object]]::new()
$checks=[Collections.Generic.List[object]]::new()
function Hash-Check([string]$path,[string]$expected,[string]$kind){
 if(-not(Test-Path -LiteralPath $path -PathType Leaf)){
  $fail.Add([pscustomobject]@{kind=$kind;path=$path;error='MISSING'});return
 }
 $actual=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
 $ok=$actual -eq $expected.ToLowerInvariant()
 $entry=[pscustomobject]@{kind=$kind;path=$path.Substring($workspace.Length+1).Replace('\','/');expected=$expected;actual=$actual;equal=$ok}
 $checks.Add($entry);if(-not $ok){$fail.Add($entry)}
}
$required=@('OBJECT_AND_SCOPE.md','ACTUAL_GLOBAL_CONSTRAINT.md','COUNTERCONFIGURATION_TESTS.md','CLAIM_VS_PRIORS.md','ATTEMPTS_AND_FAILURES.md','TASK_TO_RESULT.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','ROLE_REGISTRY.json','ROLE_EXPOSURE.md','REQUEST_RECORD.md','COMPUTATION_ACCOUNT.md','REVIEW_COVERAGE.md','LEAD_REVIEW_ADJUDICATION.md','ARCHIVE_SCOPE.md','LOCAL_ONLY_INVENTORY_001.json')
foreach($p in $required){if(-not(Test-Path -LiteralPath (Join-Path $stage $p) -PathType Leaf)){$fail.Add([pscustomobject]@{kind='required';path=$p;error='MISSING'})}}
foreach($packet in @('candidate001','candidate002')){
 $dir=Join-Path $stage $packet
 $binding=Get-Content -Raw -LiteralPath (Join-Path $dir 'FROZEN_BINDING.json')|ConvertFrom-Json
 foreach($row in $binding.files){Hash-Check (Join-Path $dir $row.path) $row.sha256 $packet}
}
$sb=Get-Content -Raw -LiteralPath (Join-Path $stage 'candidate002/SOURCE_BINDING.json')|ConvertFrom-Json
foreach($row in $sb.records){Hash-Check (Join-Path $workspace $row.source) $row.sha256 'original-source'}
$inputs=Get-Content -Raw -LiteralPath (Join-Path $stage 'INPUT_HASH_CHECK_001.json')|ConvertFrom-Json
foreach($row in $inputs.sources){Hash-Check (Join-Path $workspace $row.path) $row.sha256 'mandatory-input'}
Hash-Check (Join-Path $workspace 'data/c018_topology/T030.refs/TASK.md') '655c3de23a4aa695d06c931c62bec48baf0803084e8e86e059626295105e1ac6' 'current-task'
foreach($role in @('R1','R2')){
 $rd=Join-Path $stage ('reviews/'+$role)
 $ib=Get-Content -Raw -LiteralPath (Join-Path $rd 'INITIAL_REPORT_BINDING.json')|ConvertFrom-Json
 $rows=if($ib.PSObject.Properties.Name -contains 'bound_artifacts'){$ib.bound_artifacts}else{$ib.files}
 foreach($row in $rows){Hash-Check (Join-Path $rd $row.path) $row.sha256 ('initial-binding-'+$role)}
}
Hash-Check (Join-Path $stage 'reviews/R1/INITIAL_REPORT.md') 'ad4ac42abeb2f71cc35d2ac0e09e9cf7473cf2bf152413ba31ec2afb1109b87b' 'isolated-initial-R1'
Hash-Check (Join-Path $stage 'reviews/R2/INITIAL_REPORT.md') '10eb01ff8e54f8800d197ecf7c7a744fa7316d1d21b69055dd650973b2340281' 'isolated-initial-R2'
foreach($rolePath in @('authors/A','authors/B','authors/C','reviews/R1','reviews/R2')){
 $rd=Join-Path $stage $rolePath
 foreach($line in Get-Content -LiteralPath (Join-Path $rd 'CHECKSUMS.sha256')){
  if($line -match '^([a-fA-F0-9]{64})\s+(.+)$'){
   $expected=$Matches[1];$relative=$Matches[2]
   $target=[IO.Path]::GetFullPath((Join-Path $rd $relative))
   if(-not $target.StartsWith($rd+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Role checksum escaped role directory'}
   Hash-Check $target $expected ('role-checksum-'+$rolePath)
  }elseif($line.Trim()){$fail.Add([pscustomobject]@{kind='checksum-format';path=$rolePath;error=$line})}
 }
}
$jsonCount=0
foreach($f in Get-ChildItem -LiteralPath $stage -Recurse -File -Filter '*.json'){
 try{$null=Get-Content -Raw -LiteralPath $f.FullName|ConvertFrom-Json -Depth 100;$jsonCount++}
 catch{$fail.Add([pscustomobject]@{kind='JSON';path=$f.FullName;error=$_.Exception.Message})}
}
$rr=Get-Content -Raw -LiteralPath (Join-Path $stage 'ROLE_REGISTRY.json')|ConvertFrom-Json
if($rr.roles.Count -ne 5 -or $rr.current_owned_requests_pending -ne 0 -or @($rr.roles|Where-Object {$_.close_previous_status -ne 'completed'}).Count -ne 0){$fail.Add([pscustomobject]@{kind='role-lifecycle';error='Not all five owned contexts completed/closed'})}
$delta=Get-Content -Raw -LiteralPath (Join-Path $stage 'STATE_DELTA.json')|ConvertFrom-Json
if($delta.terminal_verdict -ne 'CHECKPOINT' -or $delta.CB -ne 'UNRESOLVED' -or $delta.SC -ne 'UNRESOLVED'){$fail.Add([pscustomobject]@{kind='scope';error='Final scope mismatch'})}
$local=Get-Content -Raw -LiteralPath (Join-Path $stage 'LOCAL_ONLY_INVENTORY_001.json')|ConvertFrom-Json
$excluded=[Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
foreach($row in $local){
 $path=[IO.Path]::GetFullPath((Join-Path $workspace $row.path))
 Hash-Check $path $row.sha256 'local-only-inventory'
 $null=$excluded.Add($path)
}
$report=[pscustomobject]@{at_utc=[DateTime]::UtcNow.ToString('o');scope='Exact current output/candidate/review/source integrity only, not proof or Goal verdict';checks=$checks;check_count=$checks.Count;valid_JSON_count=$jsonCount;failures=$fail;all_owned_closed=($rr.current_owned_contexts_open -eq 0);service_requests=0;local_only_excluded_files=$local.Count}
$report|ConvertTo-Json -Depth 12|Set-Content -LiteralPath (Join-Path $stage 'FINAL_INTEGRITY.json') -Encoding utf8
if($fail.Count){[pscustomobject]@{status='INTEGRITY_FAILURE';count=$fail.Count;failures=$fail}|ConvertTo-Json -Depth 8;exit 1}
$checksumPath=Join-Path $stage 'CHECKSUMS.sha256'
$readyPath=Join-Path $stage 'FINAL_READY.json'
$returnPath=Join-Path $stage 'evidence/FINAL_SEAL_RETURN.json'
$files=@(Get-ChildItem -LiteralPath $stage -Recurse -File | Where-Object {$_.FullName -ne $checksumPath -and $_.FullName -ne $readyPath -and $_.FullName -ne $returnPath -and -not $excluded.Contains($_.FullName)}|Sort-Object FullName)
$lines=@($files|ForEach-Object {((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.FullName.Substring($stage.Length+1).Replace('\','/'))})
[IO.File]::WriteAllLines($checksumPath,$lines,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{status='INTEGRITY_PASSED';at_utc=[DateTime]::UtcNow.ToString('o');byte_checks=$checks.Count;valid_JSON_count=$jsonCount;checksummed_files=$files.Count;local_only_files=$local.Count;checksum_sha256=(Get-FileHash -LiteralPath $checksumPath -Algorithm SHA256).Hash.ToLowerInvariant();integrity_sha256=(Get-FileHash -LiteralPath (Join-Path $stage 'FINAL_INTEGRITY.json') -Algorithm SHA256).Hash.ToLowerInvariant();exclusions=@('CHECKSUMS.sha256 self','FINAL_READY.json created after seal','evidence/FINAL_SEAL_RETURN.json actual tool return saved after execution','LOCAL_ONLY_INVENTORY_001.json listed local-only files')}|ConvertTo-Json -Depth 5
